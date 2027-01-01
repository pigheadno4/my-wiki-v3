<!-- Source URL: https://docs.stripe.com/payments/currencies/localize-prices -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Localize prices

Present and charge customers in more than [135 currencies](https://docs.stripe.com/currencies.md), which can increase conversion rates and lower processing costs.

## Local presentment options 

|  |
| **[Adaptive Pricing](https://docs.stripe.com/payments/currencies/localize-prices/adaptive-pricing.md)**

Automatically convert prices to a customer’s local currency with minimal integration effort. | **[FX Quotes API](https://docs.stripe.com/payments/currencies/localize-prices/fx-quotes-api.md)**

Select which currencies to localize, lock in exchange rates, and decide whether to pass along fees to your customers. | **[Manual currency prices](https://docs.stripe.com/payments/checkout/localize-prices/manual-currency-prices.md)**

Manually set prices in different currencies to offer the same static pricing but with greater exchange risk. |

## Compare features and availability 

|  | Adaptive pricing (Recommended) | FX Quotes API | Manual currency prices |
| --- | --- | --- | --- |
| Integration complexity | Complexity: 1/5 | Complexity: 3/5
Coding required to reduce FX risk | Complexity: 4/5
Most hands-on and most FX uncertainty |
| Best when | Your goal is to optimize conversion rates in international markets as soon as possible.

You’re comfortable automating currency conversion because you don’t want to worry about currencies, exchange rate risk, or FX fees at all.

Designed for most common use cases. | You want more control over how prices are localized.

Reducing the uncertainty from exchange rate fluctuations is a priority.

You have technical resources to manage the integration. | You want static, consistent pricing and are willing to absorb fluctuations in a currency’s exchange rates.

You’re willing to take on the additional effort required to stay informed about currency fluctuations. |
| Availability | Globally

Automatically convert prices to [over 100 currencies](https://docs.stripe.com/payments/currencies/localize-prices/adaptive-pricing.md?payment-ui=stripe-hosted#supported-currencies) | Businesses in [supported regions](https://docs.stripe.com/payments/currencies/localize-prices/fx-quotes-api.md#availability)

Automatically convert prices to [over 135 currencies](https://docs.stripe.com/currencies.md#presentment-currencies)

Use extended rate quotes for [114 local currencies](https://docs.stripe.com/payments/currencies/localize-prices/fx-quotes-api.md#pricing) | Globally |
| Integrations supported | [Payment Links](https://docs.stripe.com/payment-links.md)

[Checkout](https://docs.stripe.com/payments/checkout.md)

[Elements](https://docs.stripe.com/payments/elements.md) with the [Checkout Sessions API](https://docs.stripe.com/api/checkout/sessions.md) | [Payment Intents](https://docs.stripe.com/api/payment_intents.md)

[Transfers](https://docs.stripe.com/api/transfers.md)

[Connect](https://docs.stripe.com/connect/currencies.md) | All Stripe integrations |
| FX risk | Stripe manages exchange rate risk for you. | You can access the Stripe real-time exchange rate and lock in that rate for 5 minute, 1 hour, and 24 hour periods.

If the exchange rate changes by more than 3.5%, the rate lock expires. You can use the [webhook](https://docs.stripe.com/payments/currencies/localize-prices/fx-quotes-api.md#quote-durations-and-rate-changes) to handle expired quotes. | Prices aren’t updated based on exchange rate fluctuations. You set static prices for each product. |
| Pricing1 | 0% fee paid by Stripe users

Stripe applies a 2–4% conversion fee to the exchange rate you present to your customers, increasing their purchase price by a corresponding amount. | [Currency conversion fee](https://stripe.com/pricing) depending on location and use case.

Extended rate quotes [incur an additional fee](https://docs.stripe.com/payments/currencies/localize-prices/fx-quotes-api.md#pricing), which you can choose to pass on to your customers. | 0% fee paid by Stripe users |
| What your customers see | Your customers can see localized prices at the time of checkout. | Customers can see localized prices on your website and at checkout. | Your customers’ prices won’t change unless you monitor exchange rate fluctuations and update prices yourself. |
| The impact on your business | No changes required to your back office workflows. You’ll always receive all transactions in your preferred currency. | You can manage multiple currencies yourself by calling the FX Quotes API. | You need to handle multiple currencies in your back office workflows. |

1 Stripe’s standard transaction fees apply. See the [pricing page](https://stripe.com/pricing) for more details about these fees.

## Exchange rate 

When Stripe provides currency conversion services for transactions, we generally apply the mid-market rate based on pricing data sourced from third-party service providers. Mid-market rate is the average between the buy and the sell price of a currency. Currency conversion on Stripe is subject to fees as detailed on [our pricing page](https://stripe.com/pricing). In certain circumstances, Stripe might apply the rate at which we source the currency owed to you. For example, this can happen if a government mandates a new exchange rate or if there’s a large discrepancy in rates between our service providers. Stripe does so to mitigate exchange rate risk to you and to Stripe. In rare cases, Stripe might take other actions to mitigate risk. If we do so, we’ll provide additional notice to you.

## Conversions on disputes and refunds 

If a currency-converted payment is disputed or refunded, the amount you received is converted to the *presentment currency* (The presentment currency is the currency the customer uses to make a payment) at the current exchange rate. Exchange rates fluctuate with the market, so the rate used during the payment can differ from the rate used when a dispute or refund occurs. The amount deducted from your merchant balance depends on the current rate and this amount might be more or less than the original payment. We always refund the customer the exact amount they paid and in the currency they paid in, regardless of any rate fluctuations.

For example, if your settlement currency is EUR and you process a 60 USD payment at a rate of 0.88 EUR per 1 USD, the converted amount is 52.80 EUR (excluding the Stripe fee). If the rate is 0.86 EUR per 1 USD at the time of refund, the amount deducted from your account balance is 51.60 EUR. Learn more about how Stripe helps you manage [refunds](https://docs.stripe.com/refunds.md).
