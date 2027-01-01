---
title: "Enable Currency Conversion Using the FX Quotes API"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
canonical_url: "https://docs.stripe.com/payments/custom/localize-prices/fx-quotes-api"
original_format: webpage
raw_files:
  - "stripe-payments-currencies-localize-prices-fx-quotes-api-2026-12-29.md"
  - "stripe-payments-custom-localize-prices-fx-quotes-api-2026-12-29.md"
  - "stripe-payments-currencies-localize-prices-fx-quotes-api-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-fx-quote-api-2026-11-07.md"
  - "stripe-payments-custom-localize-prices-fx-quotes-api-2026-11-07.md"
  - "stripe-fx-quotes-api-2025.md"
tags: [stripe, fx-quotes, currency-conversion, localization, payment-intents, exchange-rate, preview]
---

## December 29, 2026 · The FX Quotes API

Merchants using Stripe’s preview FX Quotes API can set local prices and create a `PaymentIntent` with the returned quote ID. The December 29 currencies guide explicitly requires the same Stripe account, mode and current public preview API version for both requests.

- Use a restricted key with Payment Intents write access or an unrestricted secret key if a restricted key cannot be used. Install the public preview SDK shown for your language if using an SDK. The Ruby example reads `STRIPE_SECRET_KEY` on the server. The examples use `2026-12-16.preview`.
- Divide the home price by `exchange_rate` to pass the FX fee to the customer or by `base_rate` to absorb it. Express `amount` in the charge currency’s minor units. International payment method fees can also apply.
- Check the supported currency groups and regional payment or transfer durations. `none` retrieves an informational rate without a lock fee wherever that usage supports locking. Ordinary premiums depend on duration and currency pair. Instant currency conversion permits only a five-minute lock at the standard conversion fee with no additional lock fee.
- Use an extended quote before `lock_expires_at`. Rate movement exceeding 3.5% for payments or 1% for transfers invalidates it early. Stripe sends `fx_quote.expired` for either cause. Attaching an expired quote returns HTTP 400. Stripe recommends getting a new quote and updating prices.
- The mid-market fallback covers some non-card payments taking over 24 hours when the quote expires or significant market changes make it unusable. Disputes and refunds convert back to the presentment currency at the current rate.

On 2026-11-07 the guide directed SDK users to preview configuration, showed Ruby `20.1.0-beta.1` and used `2026-09-30.preview` in the examples. It illustrated `fx_quote` with a sample ID (L24–49, L109–132). On 2026-12-29 it specifies the current public preview version for both requests, key permissions and fallback, server-side Ruby key storage, and the returned quote ID on the same account and mode. Examples use `2026-12-16.preview` (L24–46, L106–129). Both dates use `hour` and `amount=12500` for 125 USD. December clarifies the charge currency’s minor unit without changing the calculation (November L109–139, December L106–136). December adds the five-minute instant conversion exception with no extra lock fee. Ordinary premiums and regional usage limits remain unchanged (November L149–185, December L146–184). These edits do not establish a rollout or retirement of earlier preview versions.

Evidence — [[raw/stripe-payments-currencies-localize-prices-fx-quotes-api-2026-12-29|The FX Quotes API, December 29]] · Setup and key permissions L22–47, localized pricing L49–88, lock durations and invalidation L90–102, quote and PaymentIntent requests L104–130, minor units and refunds L132–136, expiry and fallback L138–144, pricing L146–159, preview availability and terms L161–200.

## December 29, 2026 · Enable currency conversion using the FX Quotes API

Merchants can use Stripe’s preview FX Quotes API to set local prices, decide who bears the FX fee and attach a valid extended quote to a `PaymentIntent`. The December custom guide corrects the UK merchant example and separately documents a five-minute lock limit for instant currency conversion.

- Request access and check MCC, currency pair, region and usage support. Use quotes for commercial sales on Stripe without selectively applying favorable rates. Stripe can withdraw quotes or change supported currencies without notice.
- Use an extended quote before `lock_expires_at`. Significant rate drift can invalidate it earlier. Stripe sends `fx_quote.expired` in either case. Attaching an expired quote returns HTTP 400. Obtain a fresh quote to update prices. The mid-market fallback covers some non-card methods taking more than 24 hours when the quote expires or significant market changes make it unusable. Disputes and refunds convert to the presentment currency at the current rate.

On 2026-11-07 the UK example requested `day` and sent `amount=125` despite specifying an hour and 125 USD. On 2026-12-29 it requests `hour` and sends `amount=12500`, matching the unchanged prose and minor-unit rule (both L137–145, L152–167). December adds the standard conversion fee, no extra lock fee and five-minute limit for instant currency conversion (November L181–194, December L181–196). The ordinary premium table and payment and transfer matrix are unchanged (November L183–192, L196–217, December L183–192, L198–219).

Evidence — [[raw/stripe-payments-custom-localize-prices-fx-quotes-api-2026-12-29|Enable currency conversion using the FX Quotes API, December 29]] · Terms of use L22–32, preview examples L34–61, localized prices L63–110, locks and minor units L112–167, refunds and expiry L169–179, pricing L181–194, preview availability L196–223.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/currencies/localize-prices/fx-quotes-api

The November 7, 2026 currencies guide describes how merchants can use the preview FX Quotes API to set localized prices, choose who bears FX fees and attach a locked rate to a PaymentIntent. It specifies separate payment and transfer thresholds for early quote invalidation.

- The Ruby example uses `stripe 20.1.0-beta.1`. Both Ruby and direct API examples use `2026-09-30.preview`. Only the initial EUR-to-GBP curl example includes `Stripe-Account`. The later USD-to-GBP quote and PaymentIntent requests omit it (L24–49, L109–132).
- Divide the home price by `exchange_rate` to pass the FX fee to the customer or by `base_rate` to absorb it. International payment method fees can also apply. The supported currency groups and lock duration determine the premium, with Group 2 pricing for mixed pairs. `none` retrieves a live informational rate without a lock fee (L54–91, L99–101, L149–160).
- An extended quote can become invalid before `lock_expires_at` if the rate exceeds the applicable threshold of 3.5% for payments or 1% for transfers. Its `lock_status` becomes `expired`. Stripe sends `fx_quote.expired` for both expiry and significant drift. Attaching an expired quote returns HTTP 400. Stripe recommends obtaining a fresh quote and updating prices (L97–105, L141–143).
- The mid-market fallback covers some non-card payments taking longer than 24 hours when the quote expires or significant market changes make it unusable. Disputes and refunds convert back to the presentment currency at the current rate (L137, L145–147).
- All 18 listed regions support five-minute and one-hour payment locks. Only CA, EU, GI, NO, CH, GB and US also support day-long payment locks. BR, IN, JP, MY and TH lack transfer support. The remaining regions offer five-minute and one-hour transfer locks. Informational quotes follow each region’s supported usage types (L162–185).
- The guide links to terms and invites requests for longer locks or country support. It does not establish a change to earlier access, merchant category or commercial-use restrictions (L187–201).

> [!warning] Contradiction
> The earlier example caveat applies to the custom guide captured on the same date. The currencies guide consistently requests `hour` and converts 100 GBP at 0.8 to 125 USD, sending `amount=12500` in USD minor units with `fx_quote`. The custom guide’s `day` and `amount=125` examples should remain distinct (L109–139).

## Summary

[[stripe]] offers the FX Quotes API as a **preview** service to retrieve live exchange-rate information or extended rate quotes for currency pairs. A merchant can use `exchange_rate` to pass the Stripe FX fee into a localized price or `base_rate` to absorb it, then attach an eligible quote ID to a PaymentIntent or Transfer for supported usage. A quote is not an FX transaction offer, permanent lock guarantee, completed payment or settlement. It may be withdrawn or invalidated. The feature is limited by access, MCC, currency pair, region, usage type and lock duration.

## Access, examples and terms

Request access through Stripe's form; certain MCCs are unsupported. Use must relate to commercial goods and services sold on Stripe; selective use of extended quotes only when favorable is prohibited. Stripe may change supported currencies without notice. The page's **Ruby beta SDK example** uses `stripe 14.0.0-beta.1` and `2025-07-30.preview`; the **direct secret-key curl example** instead sends `Stripe-Version: 2025-03-31.preview`. These are separate documented examples, not proof that either version is interchangeable across interfaces or that the beta SDK is required for direct curl. Secret-key operations belong on a server.

The quote request example uses `POST /v1/fx_quotes` with `to_currency`, `from_currencies[]` and `lock_duration`. The returned `fx_quote` identity has `rates[currency].exchange_rate`, `rate_details.base_rate`, `fx_fee_rate`, `duration_premium`, `lock_expires_at`, `lock_status`, and a usage type. The US-merchant example divides 100 USD by EUR→USD `exchange_rate` 1.06053 to show 94.29 EUR with FX fee passed to the customer, or by `base_rate` 1.08295 to show 92.34 EUR while absorbing it. Cross-border payment-method fees can also apply separately.

- [[raw/stripe-changelog-endive-2026-09-30-live-mode-indicator-for-fx-quotes-2026-11-07]] — 2026-09-30.preview reference. Dated FX Quote livemode on Create, Retrieve and List responses.

### April 2025 FX Quote API preview

The April 30, 2025 announcement says the FX Quote API exposes Stripe’s then-current rates across the 135+ currencies Stripe supported and can extend a rate for 5 minutes, 1 hour, or 24 hours. It describes attaching an extended quote to a PaymentIntent or Transfer to use the quoted rate. This is the announcement’s currency scope. See the guide below for its lock and product details.

The REST table for `2025-04-30.preview` adds the `FxQuote` resource and its Create, List, and Retrieve endpoints. It lists `fx_quote` on PaymentIntent Create, Update, and Confirm requests and on the PaymentIntent object, and on the Transfer Create request and Transfer object. The PHP `fx_quote` row lists only the two objects. The REST table lists `fx_quote.expired` as an `Event.type` value and separately as a value accepted in `enabled_events` when creating or updating a webhook endpoint. The repeated `Event.type` row adds no second named event.

The release’s direct REST upgrade used `Stripe-Version: 2025-04-30.preview`. It separately directed SDK users to their corresponding versions, with beta versions in the SDK upgrade sections, and called for a webhook endpoint API version upgrade and integration testing. The guide examples above pin their own API versions.

## Locks, fees and usage

| `lock_duration` | Group 1 fee | Group 2 fee |
| --- | --- | --- |
| `none` | no extended-rate fee; current live informational quote | no extended-rate fee |
| `five_minutes` | 0.07% | 0.12% |
| `hour` | 0.10% | 0.15% |
| `day` | 0.20% | 0.30% |

A pair involving a Group 2 currency uses the Group 2 premium; same-group pairs use that group's premium. **INR is Group 1 in both captures**, alongside USD, EUR, GBP and others. BRL, CNY, KRW, MXN and PLN are Group 2 examples. The older source summary mistakenly put INR in Group 2. The table is a fee-group list, not proof that a given merchant may lock a given pair.

Use a locked quote before `lock_expires_at`; significant rate movement can invalidate it sooner and change `lock_status` to `expired`. `fx_quote.expired` covers natural expiry **or** significant drift. Attaching an expired quote to a PaymentIntent or Transfer returns HTTP 400 with `payment_intent_fx_quote_invalid` or `transfers_fx_quote_invalid`, respectively; create a new quote and update prices. A mid-market fallback applies in some non-card payment methods taking more than 24 hours when an extended quote expires or becomes unusable; it is not a general lock guarantee. Disputes and refunds use the **current** exchange rate, not the former locked rate.

### Example inconsistency and minor units

The UK/US sample prose asks for `hour` but its curl quote request sends `lock_duration=day`. It says 125 USD, while the PaymentIntent request sends `amount=125`, which is **125 minor units**, not 125 USD for a two-decimal currency. Stripe API `amount` requires integer minor units; convert and round for the target currency, including zero-decimal currencies, before using an example. The sample PaymentIntent attaches `fx_quote=fxq_...` but does not prove creation, confirmation or settlement.

## Preview availability by region and usage (2026-11-07)

The earlier **2026-04-21** capture listed 33 countries in one flat preview list. The newer capture uses the following region/usage/duration matrix; `EU` is an aggregate row and does not alone prove withdrawal of individual EU countries from the older list. A listed preview region is not merchant-specific approval. `none` informational quotes are available for a usage type wherever a lock for that usage type is listed.

| Region | Payment locks | Transfer locks |
| --- | --- | --- |
| AU | five minutes, hour | five minutes, hour |
| BR | five minutes, hour | unsupported |
| CA | five minutes, hour, day | five minutes, hour |
| EU | five minutes, hour, day | five minutes, hour |
| GI | five minutes, hour, day | five minutes, hour |
| HK | five minutes, hour | five minutes, hour |
| IN | five minutes, hour | unsupported |
| JP | five minutes, hour | unsupported |
| MY | five minutes, hour | unsupported |
| MX | five minutes, hour | five minutes, hour |
| NZ | five minutes, hour | five minutes, hour |
| NO | five minutes, hour, day | five minutes, hour |
| SG | five minutes, hour | five minutes, hour |
| CH | five minutes, hour, day | five minutes, hour |
| TH | five minutes, hour | unsupported |
| AE | five minutes, hour | five minutes, hour |
| GB | five minutes, hour, day | five minutes, hour |
| US | five minutes, hour, day | five minutes, hour |

The November wording says the two fee groups cover currencies **supported by the API**, while the earlier page described currencies **supported for locking**; their lists and fees otherwise match. This wording change does not by itself establish account-specific presentment or payment acceptance.

## Related

- [[stripe]] — Stripe company page.
- [[stripe-fx-quotes-api]] — concept overview.
- [[source-stripe-checkout-local-currency]] — local-currency options.
- [[stripe-adaptive-pricing]] — automatic localization alternative.

## Raw Sources

- [[raw/stripe-payments-currencies-localize-prices-fx-quotes-api-2026-12-29|December 29, 2026 · The FX Quotes API]]

- [[raw/stripe-payments-custom-localize-prices-fx-quotes-api-2026-12-29|December 29, 2026 · Enable currency conversion using the FX Quotes API]]

- [[raw/stripe-payments-currencies-localize-prices-fx-quotes-api-2026-11-07|payments/currencies/localize-prices/fx-quotes-api · 2026-11-07]]

- [[raw/stripe-changelog-basil-2025-04-30-fx-quote-api-2026-11-07|April 30, 2025 FX Quote API preview changelog]]
- [[raw/stripe-payments-custom-localize-prices-fx-quotes-api-2026-11-07]] — full webpage capture fetched 2026-11-07 (229 lines).
- [[raw/stripe-fx-quotes-api-2025]] — earlier full webpage capture fetched 2026-04-21 (229 lines); filename's year is not the fetch date.
