<!-- Source URL: https://docs.stripe.com/payments/currencies/localize-prices/fx-quotes-api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The FX Quotes API

Select which currencies to localize, lock in exchange rates, and decide whether to pass along fees to your customers.

Displaying prices in a customer’s local currency can improve conversion rates and payment authorization rates. To convert currencies, you must account for:

- The appropriate foreign currency amounts to display on your site before checkout.
- The current exchange rates and foreign exchange (FX) fees for transactions.
- The amount of money credited to your Stripe balance in your currency.
- The frequency of exchange rate changes and when to update localized prices.

The [FX Quotes API](https://docs.stripe.com/api/fx_quotes.md?api-version=preview) provides the following currency conversion capabilities:

- **Current exchange rates:** Stripe’s current exchange rate for any given currency pair.
- **Extended exchange rate quotes:** Create a 5 minute, 1 hour, or 24 hour rate quote to reduce the uncertainty from FX fluctuations.
- **FX fee information:** Details about Stripe’s FX fees for your transactions, helping you estimate settlement amounts before payment costs.

## Set up to use the FX Quotes API 

Use the current public preview API version for both the FX quote and the PaymentIntent that uses it.

Use a [restricted API key](https://docs.stripe.com/keys/restricted-api-keys.md) with **Write** access to **Payment Intents**. If you can’t use a restricted key, use an unrestricted secret key.

#### Use Stripe's SDK

Install the [public preview SDK](https://docs.stripe.com/sdks/versioning.md#public-preview-release-channel) version shown in the request examples for your language. For Ruby, [store your API key](https://docs.stripe.com/keys-best-practices.md) in the `STRIPE_SECRET_KEY` environment variable on your server.

```ruby
require 'stripe'
client = Stripe::StripeClient.new(ENV.fetch('STRIPE_SECRET_KEY'), stripe_version: '2026-12-16.preview')
```

#### Call the API directly

```curl
curl https://api.stripe.com/v1/fx_quotes \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d to_currency=gbp \
  -d "from_currencies[]=eur" \
  -d lock_duration=day
```

## Set the optimal localized price 

Using the rates from the FX Quotes API, you can set your localized prices for other countries based on the price you charge customers in your home country. When finalizing your localized prices, consider any local market pricing nuances and whether you want to round prices to the nearest whole number.

To make sure that you receive the same amount regardless of the currency your customer pays in, you can pass Stripe’s FX fee to the customer. For example, say you’re a US-based business that wants to sell your 100 USD product in France. To calculate the equivalent price in EUR, use the `exchange_rate` parameter to pass the FX fee to the customer. If you don’t want to pass on this fee, use the `base_rate` parameter. The following example response shows a quote created to convert prices presented in the local currency, EUR, to your settlement currency, USD:

```json
{
  "id": "fxq_1R6BWhL05bA97JHQELB5EROs",
  "object": "fx_quote",
  "created": 1742824731,
  "livemode": false,
  "lock_duration": "five_minutes",
  "lock_expires_at": 1742825031,
  "lock_status": "active",
  "to_currency": "usd",
  "rates": {
    "eur": {
      "exchange_rate": 1.06053,
      "rate_details": {
        "base_rate": 1.08295,
        "duration_premium": 0.0007,
        "fx_fee_rate": 0.02,
        "reference_rate": 1.0827,
        "reference_rate_provider": "ecb"
      }
    }
  },
  "usage": {
    "payment": {
      "destination": null,
      "on_behalf_of": null
    },
    "transfer": null,
    "type": "payment"
  }
}
```

Using the above example, to pass on the FX fee to the customer, divide the product price (100 USD) by the exchange rate (1.06053) to get the price for your customers in France inclusive of the FX fee: 94.29 EUR. If you don’t want to pass on the FX fee, divide the product price (100 USD) by the base rate (1.08295) for the price excluding the FX fee: 92.34 EUR. Cross-border transactions also carry an international payment method fee, depending on the geography and payment method. See Stripe’s [pricing page](https://stripe.com/pricing) for more details.

## Quote durations and rate changes 

If you’re interested in a longer quote `lock_duration`, contact us using the form at the bottom of this page.

When you localize your pricing using exchange rate information provided by the FX Quotes API, you might want certainty around how long a given rate is valid. The FX Quotes API offers three time periods for `lock_duration`: `five_minutes`, `hour`, and `day`. This duration indicates that your transaction will be converted at the quoted exchange rate as long as you use the provided rate before it expires, as indicated by `lock_expires_at`.

The FX Quotes API also provides exchange rate information for the current live Stripe exchange rate. For this, set `lock_duration` to `none`.

When `lock_duration` is set to 5 minutes, 1 hour, or 1 day, the `duration_premium` field includes [the fee charged for the extended rate quote](https://docs.stripe.com/payments/currencies/localize-prices/fx-quotes-api.md#pricing). To determine the right lock duration, consider how regularly local prices are refreshed and how long a checkout session lasts.

Currency markets might experience volatility, affecting our ability to honor a given quote. An extended rate quote created for payments has a 3.5% rate threshold, and an extended rate quote for transfers has a 1% rate threshold. If an exchange rate exceeds these thresholds, the extended rate quote is invalidated, with `lock_status` changing to `expired`.

When you use an expired quote for a PaymentIntent or Transfer, you receive an `error.code` of either [payment_intent_fx_quote_invalid](https://docs.stripe.com/error-codes.md#payment-intent-fx-quote-invalid) or [transfers_fx_quote_invalid](https://docs.stripe.com/error-codes.md#transfers-fx-quote-invalid). You can use these error codes to [handle expired quotes](https://docs.stripe.com/payments/currencies/localize-prices/fx-quotes-api.md#webhook-integration).

## Use locked exchange rates to localize prices 

As an example, if you’re a UK-based business that localizes prices for US customers, and you want to receive 100 GBP regardless of changes in the USD-GBP exchange rate. In this scenario, we recommend fetching an extended rate quote with a `lock_duration` of `hour`:

```curl
curl https://api.stripe.com/v1/fx_quotes \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d to_currency=gbp \
  -d "from_currencies[]=usd" \
  -d lock_duration=hour
```

If you want to show the European Central Bank’s exchange rates as a reference, the [FX Quotes](https://docs.stripe.com/api/fx_quotes/object.md?api-version=preview#fx_quote_object-rates-%3Cfrom_currency%3E.rate_details-reference_rate_provider) object contains all of the rates that the [European Central Bank supports](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html).

If the latest exchange rate for USD is, for example, 0.8, divide your price (100 GBP) by the exchange rate (0.8) to calculate your localized price: 125 USD. Because this exchange rate is locked for the next hour, you can show 125 USD to your US customers, from your site to the checkout page.

To create a `PaymentIntent` with the localized price, set `fx_quote` to the `id` returned when you created the FX quote. Use the same Stripe account and mode for both requests.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d amount=12500 \
  -d currency=usd \
  -d "fx_quote={{FX_QUOTE_ID}}"
```

### Handle minor units 

Stripe [converts disputed or refunded payments](https://docs.stripe.com/payments/currencies/localize-prices.md) back to the presentment currency at the current exchange rate, instead of at the previous rate.

After applying the exchange rate from the [FX Quotes API](https://docs.stripe.com/api/fx_quotes.md?api-version=preview), express `amount` in the charge *currency’s minor unit* (The Stripe API expects currency values using the given denomination's smallest unit represented without decimals. For example, enter 1099 to charge 10.99 USD (or any other two-decimal currency). Enter 10 to charge 10 JPY (or any other zero-decimal currency)). See [minor units in API amounts](https://docs.stripe.com/currencies.md#minor-units) and [zero-decimal currencies](https://docs.stripe.com/currencies.md#zero-decimal).

## Handle quote expiration 

Stripe sends an `fx_quote.expired` webhook when a quote becomes invalid due to expiration or significant rate drifts. Attaching an already expired `FX Quote` object to the Payment Intents API or Transfer API returns a `400` status code. We recommend subscribing to the `fx_quote.expired` webhook event and creating a new extended rate quote after receiving the event so that localized prices can be updated based on the new `FX Quote` object.

### Mid-market rate fallback 

Some [non-card payment methods](https://stripe.com/guides/payment-methods-guide#2-choosing-the-right-payment-methods-for-your-business) take longer to process payments than a 24-hour locking period covers. For these payments, the extended rate quote might expire or become unusable because of significant mid-market rate changes. In these cases, we use the mid-market rate to process the payment.

## Pricing 

We don’t charge for extended rate quotes with a lock duration of `none`. When `lock_duration` is set to `five_minutes`, `hour`, or `day`, Stripe charges a fee to cover the risk and cost incurred. You can see this fee in the `duration_premium` field and it’s added to the `base_rate` to calculate the `exchange_rate`.

The exact fee depends on the `lock_duration`, and the currency pair used for the currency conversion. Refer to the table below to calculate the fee for an extended rate quote. If you’re converting from a currency in Group 2 to a currency in Group 1 (or the other way around), the fee listed for Group 2 applies. For example, a USD-KRW currency pair with a 1-hour duration has a 0.15% fee because KRW is in Group 2. If both currencies are in the same group, the fee for that group applies.

The FX Quote API only supports the currencies in the following two groups:

| Group | 5 minutes | 1 hour | 24 hours |
| --- | --- | --- | --- |
| **Group 1:** aed, aud, awg, bbd, bhd, bmd, bsd, cad, chf, dkk, eur, gbp, hkd, idr, inr, jod, jpy, kwd, myr, nzd, omr, pab, ron, sar, sek, sgd, thb, usd, xcd, yer | 0.07% | 0.10% | 0.20% |
| **Group 2:** afn, all, amd, ang, aoa, azn, bam, bdt, bif, bnd, bob, brl, bwp, bzd, clp, cny, cop, crc, cve, czk, djf, dop, dzd, fkp, gel, gip, gmd, gnf, gtq, gyd, hnl, htg, huf, ils, isk, jmd, kes, kgs, khr, krw, kyd, kzt, lkr, lrd, mad, mdl, mga, mkd, mnt, mop, mur, mvr, mxn, mzn, nad, nok, npr, pen, php, pkr, pln, pyg, qar, rsd, rwf, shp, std, tjs, tnd, try, ttd, twd, tzs, uah, ugx, uyu, uzs, vnd, xaf, xof, xpf, zar, zmw | 0.12% | 0.15% | 0.30% |

Rate locking for [instant currency conversion](https://docs.stripe.com/treasury/convert-funds.md) charges the standard [currency conversion fee](https://docs.stripe.com/treasury/convert-funds/availability.md#supported-currencies-and-pricing) with no additional fee, but limits locking to 5 minutes.

## Availability (Preview)

The FX Quotes API is available in the following countries, and you can use it to display localized prices in the [supported currencies](https://docs.stripe.com/currencies.md#presentment-currencies). The following table shows which regions support payment and transfer usage types, along with their available lock durations. Any region that supports locking for a given usage type, also supports the `none` lock duration to retrieve informational quotes.

| Country | Payment lock durations | Transfer lock durations |
| --- | --- | --- |
| AU | `five_minutes`, `hour` | `five_minutes`, `hour` |
| BR | `five_minutes`, `hour` | Not supported |
| CA | `five_minutes`, `hour`, `day` | `five_minutes`, `hour` |
| EU | `five_minutes`, `hour`, `day` | `five_minutes`, `hour` |
| GI | `five_minutes`, `hour`, `day` | `five_minutes`, `hour` |
| HK | `five_minutes`, `hour` | `five_minutes`, `hour` |
| IN | `five_minutes`, `hour` | Not supported |
| JP | `five_minutes`, `hour` | Not supported |
| MY | `five_minutes`, `hour` | Not supported |
| MX | `five_minutes`, `hour` | `five_minutes`, `hour` |
| NZ | `five_minutes`, `hour` | `five_minutes`, `hour` |
| NO | `five_minutes`, `hour`, `day` | `five_minutes`, `hour` |
| SG | `five_minutes`, `hour` | `five_minutes`, `hour` |
| CH | `five_minutes`, `hour`, `day` | `five_minutes`, `hour` |
| TH | `five_minutes`, `hour` | Not supported |
| AE | `five_minutes`, `hour` | `five_minutes`, `hour` |
| GB | `five_minutes`, `hour`, `day` | `five_minutes`, `hour` |
| US | `five_minutes`, `hour`, `day` | `five_minutes`, `hour` |

## Terms of use 

By using the FX Quotes API, you agree to the following [Terms of Service](https://www.stripe.com/legal/fxquotes)

### Interested in the FX Quotes API?

If you're interested in a longer quote lock duration or country support, enter your email below.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/currencies/localize-prices/fx-quotes-api" \
  -d '{"email": "EMAIL", "preview": "fxquotes_beta_preview"}'
```
