---
title: "Stripe FX Quotes API"
type: concept
category: technology
tags: [stripe, fx-quotes, currency-conversion, localization, payment-intents, exchange-rate, preview]
---

## Definition

The FX Quotes API is a Stripe preview feature that gives merchants access to current or time-locked exchange rates for currency pairs. Unlike Adaptive Pricing (which auto-converts with 0% merchant fee), FX Quotes lets merchants control which currencies to localize, whether to pass the FX fee to customers, and how long a rate is locked.

- [[source-stripe-fx-quotes-api#April 2025 FX Quote API preview|April 2025 FX Quote API preview]] — See the April 2025 FX Quote API preview for its original REST operations, version header, and expiry event registration.

## When to Use vs Adaptive Pricing

| | FX Quotes API | Adaptive Pricing |
| --- | --- | --- |
| Rate control | Merchant sets prices using API rates | Stripe auto-converts |
| Merchant fee | The merchant can absorb the FX fee using `base_rate` or pass it on using `exchange_rate`. Extended locks generally add a duration premium. Instant currency conversion permits a five-minute lock at the standard conversion fee with no additional lock fee. | 0% |
| Customer fee | Optional — can absorb or pass on | 2–4% always |
| Integration | Manual (PaymentIntent + fx_quote param) | Declarative (Dashboard + adaptivePricing flag) |
| API | Payment Intents | Checkout Sessions |
| Status | Preview (gated) | GA |

## Price Calculation

```
# Pass FX fee to customer
localized_price = your_price / exchange_rate   # includes Stripe fee

# Absorb FX fee
localized_price = your_price / base_rate       # excludes Stripe fee
```

## Lock Durations

The table covers ordinary extended quotes. Instant currency conversion limits the lock to five minutes and charges only the standard conversion fee. See [[source-stripe-fx-quotes-api#December 29, 2026 · Enable currency conversion using the FX Quotes API|December 29 guide]].

| Duration | Cost (Group 1) | Cost (Group 2) |
| --- | --- | --- |
| `none` | Free (live rate) | Free |
| `five_minutes` | 0.07% | 0.12% |
| `hour` | 0.10% | 0.15% |
| `day` | 0.20% | 0.30% |

- **Group 1**: Major currencies (USD, EUR, GBP, JPY, AUD, CAD, CHF, SGD, etc.)
- **Group 2**: Currencies including BRL, CNY, KRW, MXN and PLN (INR belongs to Group 1).
- If one currency is Group 2, the Group 2 rate applies

## Integration Pattern

```bash

- [[source-stripe-connect-currencies-fx-quotes-api#Quote scope by charge type]] — November 2026 Connect guide for quoted charge and transfer legs, fee currency and refund or payout limits.

- [[source-stripe-connect-currencies-fx-quotes-api#November 2026 Connect FX Quotes]] — Dated Connect FX Quotes account modes and transfer integration.

# 1. Get quote
POST /v1/fx_quotes
  to_currency=gbp
  from_currencies[]=usd
  lock_duration=hour

# 2. Set localized price using exchange_rate or base_rate

# 3. Attach to PaymentIntent (illustrative fields only)
POST /v1/payment_intents
  amount=<integer minor units for the USD price>
  currency=usd
  fx_quote=fxq_...
```

**Custom pricing example.** The November 7 example describes a one-hour lock and 125 USD but sends `lock_duration=day` and `amount=125` (125 cents). The [[source-stripe-fx-quotes-api#December 29, 2026 · Enable currency conversion using the FX Quotes API|December 29 guide]] uses `lock_duration=hour` and `amount=12500` in that example. Use the intended duration and express USD amounts in cents.

## Expired Quotes

A quote can expire at `lock_expires_at` or be invalidated early by significant rate drift; `lock_status` becomes `expired` and `fx_quote.expired` can notify either case. Attaching an expired quote to a PaymentIntent or Transfer returns HTTP 400 with `payment_intent_fx_quote_invalid` or `transfers_fx_quote_invalid`, respectively. Create a new quote and update prices; a mid-market fallback is limited to some non-card methods that take more than 24 hours.

Mid-market rate fallback: the captures limit it to some non-card payment methods taking more than 24 hours when an extended quote expires or can no longer be applied.

## Key Restrictions

- Disputes/refunds use **current** rate, not original locked rate
- Cannot selectively use locked rates only when favorable (terms of use)
- Preview availability: the 2026-04-21 capture gave a flat list of 33 countries; the 2026-11-07 capture replaces it with an 18-region matrix by payment versus transfer usage and duration. BR, IN, JP, MY and TH have payment locks but no transfer support; day appears for payment in CA, EU, GI, NO, CH, GB and US, and nowhere for transfer. `none` informational quotes follow supported usage types. The EU aggregate row does not establish withdrawal of earlier individually listed EU countries or any merchant's access.
- Certain MCCs not supported
- Earlier examples showed Ruby `2025-07-30.preview` and curl `2025-03-31.preview`. The [[source-stripe-fx-quotes-api#December 29, 2026 · The FX Quotes API|December 29 guide]] uses `2026-12-16.preview` in both examples. Use the current public preview API version for both the quote and the PaymentIntent, on the same Stripe account and in the same mode. Use a restricted key with Payment Intents write access, or an unrestricted secret key if a restricted key cannot be used. The examples do not establish when an earlier version stops working.

## Key Players

- [[stripe]] — the sole provider of this API

## Sources

- [[source-stripe-fx-quotes-api#November 2026 · payments/currencies/localize-prices/fx-quotes-api]] — November 2026 currencies guide for merchant price localization, preview PaymentIntent examples and quote invalidation thresholds by usage.

> [!warning] Contradiction
> **Historical examples.** The November 7 currencies guide used `hour` and `amount=12500` for 125 USD. The November 7 custom guide used `day` and `amount=125`. The December 29 custom example corrected both values. See [[source-stripe-fx-quotes-api#November 2026 · payments/currencies/localize-prices/fx-quotes-api]]. See the [[source-stripe-fx-quotes-api#December 29, 2026 · Enable currency conversion using the FX Quotes API|December 29 guide]].

- [[source-stripe-fx-quotes-api]] — primary reference: preview FX rates, payment/transfer duration matrix, fee groups, versioned examples, minor-unit and expiry caveats

## December 2026 documentation

- [[source-stripe-fx-quotes-api#December 29, 2026 · The FX Quotes API|The FX Quotes API]] — Stripe currencies preview guide for creating a `PaymentIntent` with an FX quote on the same account and mode, with `2026-12-16.preview` examples.

- [[source-stripe-fx-quotes-api#December 29, 2026 · Enable currency conversion using the FX Quotes API|Enable currency conversion using the FX Quotes API]] — Stripe custom payments preview guide for setting local prices, attaching an FX quote to a `PaymentIntent` in minor units and distinguishing the five-minute instant conversion lock.
