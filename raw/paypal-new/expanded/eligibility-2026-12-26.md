<!-- Source URL: https://developer.paypal.com/expanded/eligibility.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Check eligibility
description: Learn about the countries, currencies, and card brands supported by
  Expanded Checkout, and how to ensure your integration is eligible to accept
  payments.
badges:
  - type: neutral
    text: JavaScript SDK
---

# Check eligibility (/expanded/eligibility)



Expanded Checkout lets merchants accept payments from customers around the world. It supports multiple countries, currencies, card brands, and payment methods in a single integration.

Each country has a set of supported currencies. Each currency maps to one or more card brands. When a customer pays, PayPal routes the transaction through the correct card brand and currency for that country.

Expanded Checkout payments are available for 37 countries and 22 currencies.

## Supported countries and currencies [#supported-countries-and-currencies]

Review the card brand currency table to find the card brands and currencies supported in each country.

The table covers:

* Country name and country code
* Supported currencies for each country

| Country             | Card brand                                                                                                                                                                               | Currencies                                                                                                     |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| Australia (AU)      | Mastercard, Visa, American Express, eftpos (AUD only)                                                                                                                                    | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY1, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| Austria (AT)        | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY1, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| Belgium (BE)        | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY1, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| Bulgaria (BG)       | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY1, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| Canada (CA)         | Mastercard, Visa, American Express (CAD and USD only), JCB (CAD only)                                                                                                                    | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY1, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| China (CN)          | Mastercard, Visa                                                                                                                                                                         | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY1, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| Cyprus (CY)         | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY1, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| Czech Republic (CZ) | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY1, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| Denmark (DK)        | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY1, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| Estonia (EE)        | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY1, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| Finland (FI)        | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| France (FR)         | Mastercard, Visa, American Express, Carte Bancaire (EUR only)                                                                                                                            | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Germany (DE)        | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Greece (GR)         | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Hong Kong (HK)      | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Hungary (HU)        | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Ireland (IE)        | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Italy (IT)          | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Japan (JP)          | Mastercard, Visa, American Express (AUD, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, JPY, NOK, NZD, PLN, SEK, SGD, and USD only), JCB (JPY only), Diners                                     | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Latvia (LV)         | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Liechtenstein (LI)  | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Lithuania (LT)      | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Luxembourg (LU)     | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Malta (MT)          | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Mexico (MX)         | Mastercard, Visa, American Express                                                                                                                                                       | MXN                                                                                                            |
| Netherlands (NL)    | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Norway (NO)         | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Poland (PL)         | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Portugal (PT)       | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Romania (RO)        | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Singapore (SG)      | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Slovakia (SK)       | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Slovenia (SI)       | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD0, USD |
| Spain (ES)          | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| Sweden (SE)         | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| United Kingdom (GB) | Mastercard, Visa, American Express                                                                                                                                                       | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |
| United States (US)  | Mastercard, Visa, American Express, Discover (USD only), Debit networks (Star/Star Access, Pulse, Nyce, Accel) (USD only), China Union Pay (USD only), JCB (USD only), Diners (USD only) | AUD, BRL, CAD, CHF, CZK, DKK, EUR, GBP, HKD, HUF, ILS, JPY0, MXN, NOK, NZD, PHP, PLN, SEK, SGD, THB, TWD, USD  |

0 - Zero-digit currency; no decimal places or fractions.

## 3D Secure authentication [#3d-secure-authentication]

3D Secure is available for Expanded Checkout payment integrations.

If you are based in Europe, you may be subject to the Second Payment Services Directive (PSD2):

* Include 3D Secure as part of your integration.
* Pass the cardholder's billing address as part of the transaction processing.

Visit our [PayPal PSD2](https://www.paypal.com/uk/webapps/mpp/PSD2) page to learn more.

## Supported payment methods [#supported-payment-methods]

Expanded Checkout supports the following payment methods:

| Payment method   | Payment type                                      | Countries                                                                                                                                                                            | Refunds         |
| ---------------- | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------- |
| PayPal           | Digital wallet                                    | [Country support](https://www.paypal.com/webapps/mpp/country-worldwide)                                                                                                              | Yes             |
| Pay Later        | Loan                                              | Australia, France, Germany, Italy, Spain, United Kingdom, United States                                                                                                              | Yes             |
| PayPal Credit    | Revolving line of credit similar to a credit card | United States, United Kingdom                                                                                                                                                        | Yes             |
| Venmo            | Digital wallet                                    | United States                                                                                                                                                                        | Yes             |
| American Express | Credit card                                       | [PayPal Checkout country support](https://www.paypal.com/webapps/mpp/country-worldwide), [Advanced credit and debit country support](/v5/expanded/overview/)                         | Yes             |
| Apple Pay        | Push                                              | [Country support](/v5/apple-pay/integrate/#supported-countries-and-currencies)                                                                                                       | Up to 180 days  |
| Bancontact       | Bank redirect                                     | **Buyer country:** Belgium &#x2A;*Merchant countries:** All [PayPal-supported countries](https://www.paypal.com/webapps/mpp/country-worldwide) except Brazil, Russia, and Japan.     | Within 180 days |
| BLIK             | Bank redirect                                     | **Buyer country:** Poland &#x2A;*Merchant countries:** All [PayPal-supported countries](https://www.paypal.com/webapps/mpp/country-worldwide) except Brazil, Russia, and Japan.      | Within 180 days |
| Discover         | Credit card                                       | [PayPal Checkout country support](https://www.paypal.com/webapps/mpp/country-worldwide), [Advanced credit and debit country support](/v5/expanded/overview/)                         | Yes             |
| eps              | Bank redirect                                     | **Buyer country:** Austria &#x2A;*Merchant countries:** All [PayPal-supported countries](https://www.paypal.com/webapps/mpp/country-worldwide) except Brazil, Russia, and Japan.     | Within 180 days |
| Google Pay       | Push                                              | [Country support](/v5/google-pay/integrate/#supported-countries-and-currencies)                                                                                                      | Up to 180 days  |
| iDEAL            | Bank redirect                                     | **Buyer country:** Netherlands &#x2A;*Merchant countries:** All [PayPal-supported countries](https://www.paypal.com/webapps/mpp/country-worldwide) except Brazil, Russia, and Japan. | Within 180 days |
| Mastercard       | Credit card                                       | [PayPal Checkout country support](https://www.paypal.com/webapps/mpp/country-worldwide), [Advanced credit and debit country support](/v5/expanded/overview/)                         | Yes             |
| Multibanco       | Voucher                                           | **Buyer country:** Portugal &#x2A;*Merchant countries:** All [PayPal-supported countries](https://www.paypal.com/webapps/mpp/country-worldwide) except Brazil, Russia, and Japan.    | No              |
| MyBank           | Bank redirect                                     | **Buyer country:** Italy &#x2A;*Merchant countries:** All [PayPal-supported countries](https://www.paypal.com/webapps/mpp/country-worldwide) except Brazil, Russia, and Japan.       | Within 180 days |
| Pay upon Invoice | Deferred payment                                  | **Buyer country:** Germany                                                                                                                                                           | Within 180 days |
| Przelewy24       | Bank redirect                                     | **Buyer country:** Poland &#x2A;*Merchant countries:** All [PayPal-supported countries](https://www.paypal.com/webapps/mpp/country-worldwide) except Brazil, Russia, and Japan.      | Within 180 days |
| Trustly          | Bank redirect                                     | Austria<br />Germany<br />Denmark<br />Estonia<br />Spain<br />Finland<br />United Kingdom<br />Lithuania<br />Latvia<br />Netherlands<br />Norway<br />Sweden                       | Up to 365 days  |
| Visa             | Credit card                                       | [PayPal Checkout country support](https://www.paypal.com/webapps/mpp/country-worldwide), [Advanced credit and debit country support](/v5/expanded/overview/)                         | Yes             |

## Common errors [#common-errors]

**Unsupported currency for a country:** Each country only accepts specific currencies. Check the card brand currency table before setting the currency in your API request. Sending an unsupported currency returns an error.

**Missing card brand configuration:** Some card brands require activation before use. Confirm your account supports the card brands listed for your target country.

**Wrong country code:** Use the ISO 3166-1 alpha-2 country code. An incorrect code causes the transaction to fail or route incorrectly.

## Next steps [#next-steps]

After reviewing the supported countries and currencies, take these steps:

1. Identify the countries and currencies your business needs.
2. Confirm your PayPal account has those card brands enabled.
3. Update your checkout integration to pass the correct country and currency values.
