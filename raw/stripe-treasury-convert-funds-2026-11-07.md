<!-- Source URL: https://docs.stripe.com/treasury/convert-funds -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Convert funds

Instantly convert between currencies on Stripe.

Instant currency conversion lets you convert balances that you accrue through [multi-currency settlement](https://docs.stripe.com/payouts/multi-currency-settlement.md) or by funding your [financial account](https://docs.stripe.com/treasury.md). You can convert balances in the Dashboard or programmatically using the private-preview API and the funds become instantly available in your balance.

If your *financial account* (You can use a financial account to store, transfer, convert, or spend funds) holds a stablecoin balance, see [Convert between stablecoin and fiat balances](https://docs.stripe.com/treasury/convert-funds.md#stablecoin-conversions).

## Availability

Instant currency conversion is available in the following locations:

- AU
- CA
- CH
- EU
- GB
- LI
- NO
- SG
- US

## Convert currencies instantly 

#### Dashboard

To instantly convert currencies in the Dashboard:

1. Go to the [Treasury](https://dashboard.stripe.com/treasury) page, then click **Convert**.
2. On the conversion details page, select the currencies to convert and enter the amount.
3. Click **Submit**. You’ll see the funds instantly available in your balance.

## Supported currencies and pricing

Pricing depends on the currencies you convert from and to. Stripe applies the higher applicable currency conversion rate for the currency pair.

### Australia (AU)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 1,450,000 AUD | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |

### Austria (AT)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Belgium (BE)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Bulgaria (BG)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Canada (CA)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 1,400,000 CAD | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |

### Croatia (HR)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Cyprus (CY)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Czech Republic (CZ)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Denmark (DK)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Estonia (EE)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Finland (FI)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### France (FR)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Germany (DE)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Greece (GR)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Hungary (HU)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Ireland (IE)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Italy (IT)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Latvia (LV)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Liechtenstein (LI)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Lithuania (LT)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Luxembourg (LU)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Malta (MT)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Netherlands (NL)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Norway (NO)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Poland (PL)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Portugal (PT)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Romania (RO)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Singapore (SG)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.35% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.35% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.35% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.35% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.35% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.35% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.35% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.35% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 1,300,000 SGD | 1,000,000 USD equivalent | 0.35% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.35% of converted amount |

### Slovakia (SK)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Slovenia (SI)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Spain (ES)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Sweden (SE)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 900,000 EUR | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### Switzerland (CH)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 750,000 GBP | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### United Kingdom (GB)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CZK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| DKK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 750,000 GBP | 1,000,000 USD equivalent | 0.5% of converted amount |
| HKD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| HUF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NOK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| PLN | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| RON | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SEK | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| SGD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 50,000 USD | 1,000,000 USD | 0.5% of converted amount |
| ZAR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |

### United States (US)

| Converting into | Daily limit (payments balance) | Daily limit (financial account) | Currency pricing |
| --- | --- | --- | --- |
| AUD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CAD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| CHF | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| EUR | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| GBP | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| JPY | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| NZD | 50,000 USD equivalent | 1,000,000 USD equivalent | 0.5% of converted amount |
| USD | 1,000,000 USD | 1,000,000 USD | 0.5% of converted amount |

The minimum conversion amount depends on the currency you are converting from. For most currencies, the minimum is one major unit (for example, 1 USD or 1 EUR). Some currencies have a higher minimum: HUF (5 HUF), JPY (200 JPY).

You can convert funds up to the daily per-currency limit shown in the preceding table. The limit depends on whether you convert funds in your payment balance or in your [financial account](https://docs.stripe.com/treasury.md).

If you need higher daily conversion limits, or are interested in additional currencies, [contact us](mailto:icc-feedback@stripe.com).

## Available balances for instant currency conversion

Instant currency conversion works with available balances (funds that have [settled into your Stripe balance](https://docs.stripe.com/payments/balances.md)). Daily automatic payouts affect the amount available for conversion. To make sure funds remain available, you can switch from daily automatic payouts to manual payouts. To keep your daily payout schedule, consider [setting a minimum balance](https://docs.stripe.com/payouts/minimum-balances-for-automatic-payouts.md) on your [Payout settings](https://dashboard.stripe.com/settings/payouts) page.

## Instant currency conversion for Connect

### Embedded currency management (Private preview)

You can allow connected accounts to receive, settle, and convert currencies through the [Express Dashboard](https://docs.stripe.com/connect/express-dashboard.md#balance) or [Balances embedded component](https://docs.stripe.com/connect/supported-embedded-components/balances.md).

### Get access to embedded currency management

Enter your email to request access to the private preview.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/treasury/convert-funds" \
  -d '{"email": "EMAIL", "preview": "connect_currency_management_preview"}'
```

## Convert between stablecoin and fiat balances 

To convert between stablecoin and a fiat currency, your financial account must support holding balances in both currencies.

Converting between USD and a stablecoin balance (OUSD or USDC) doesn’t involve foreign exchange, because both OUSD and USDC are pegged to the US dollar. Any other pair involves a currency conversion at the current exchange rate.

Your financial account holds only one stablecoin as its storage currency at a time, so you can’t use this flow to convert directly between an OUSD balance and a USDC balance. If you fund or pay out using a different stablecoin than your storage currency, Stripe converts it automatically at the time of transfer. See [Stablecoin balances](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances) for details.

To convert between a stablecoin balance and a fiat balance in the Dashboard:

1. Go to the [Treasury](https://dashboard.stripe.com/treasury) page, then click **Convert**.
2. Select the balances to convert between and enter the amount.
3. Click **Submit**.

Stripe also converts your stablecoin balance when you pay it out to a bank account in a different currency. See [Move money from a stablecoin balance](https://docs.stripe.com/treasury/transfer.md#stablecoin-payouts).
