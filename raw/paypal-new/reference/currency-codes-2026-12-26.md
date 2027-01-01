<!-- Source URL: https://developer.paypal.com/reference/currency-codes.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Currency codes
description: Look up the currency codes that PayPal REST APIs accept for
  payments and settlement.
---

# Currency codes (/reference/currency-codes)



Specify currencies in request URI and body parameters using [three-character ISO-4217](https://en.wikipedia.org/wiki/ISO_4217#Active_codes) codes. The correct currency code ensures PayPal processes and settles transactions in the intended currency.

The PayPal REST API supports merchants in many countries. Supported currencies depend on the payment type: PayPal payments or direct credit card payments.

> **Note:** To receive payments in a currency that you do not hold in your PayPal account, [configure your payment receiving preferences](#payment-receiving-preferences). Otherwise, the payment stays pending until you approve it manually in your PayPal account.

| Currency             | Code  | Notes                                               |
| -------------------- | ----- | --------------------------------------------------- |
| Australian Dollar    | `AUD` |                                                     |
| Brazilian Real ¹     | `BRL` |                                                     |
| Canadian Dollar      | `CAD` |                                                     |
| Chinese Renminbi ¹   | `CNY` |                                                     |
| Czech Koruna         | `CZK` |                                                     |
| Danish Krone         | `DKK` |                                                     |
| Euro                 | `EUR` |                                                     |
| Hong Kong Dollar     | `HKD` |                                                     |
| Hungarian Forint     | `HUF` | Zero-digit currency: no decimal places or fractions |
| Israeli New Shekel   | `ILS` |                                                     |
| Japanese Yen         | `JPY` | Zero-digit currency: no decimal places or fractions |
| Malaysian Ringgit ¹  | `MYR` |                                                     |
| Mexican Peso         | `MXN` |                                                     |
| New Taiwan Dollar    | `TWD` | Zero-digit currency: no decimal places or fractions |
| New Zealand Dollar   | `NZD` |                                                     |
| Norwegian Krone      | `NOK` |                                                     |
| Philippine Peso      | `PHP` |                                                     |
| Polish Złoty         | `PLN` |                                                     |
| Pound Sterling       | `GBP` |                                                     |
| Singapore Dollar     | `SGD` |                                                     |
| Swedish Krona        | `SEK` |                                                     |
| Swiss Franc          | `CHF` |                                                     |
| Thai Baht            | `THB` |                                                     |
| United States Dollar | `USD` |                                                     |

¹ This currency is supported as a payment currency (buyer currency) or settlement currency (holding currency) only for in-country PayPal accounts. If the settlement account is based outside the country, PayPal converts money into the account's primary currency with the applicable currency conversion rate, which includes a spread or fee.

## Payment receiving preferences [#payment-receiving-preferences]

If you have a PayPal Premier or Business account, configure your payment receiving preferences to handle payments automatically. You can convert any payment into your primary currency or block certain types of payments. Set these preferences in your PayPal account under **Account Settings > Payment preferences**.

## Related resources [#related-resources]

* For a list of countries that PayPal supports, see [Country codes](/reference/country-codes/).
* For country-specific offerings and limitations, see [PayPal Offerings Worldwide](https://www.paypal.com/webapps/mpp/country-worldwide).
