<!-- Source URL: https://docs.stripe.com/treasury/convert-funds -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Convert funds between currencies

Instantly convert between currencies on Stripe.

Instant currency conversion lets you convert balances that you accrue through [multi-currency settlement](https://docs.stripe.com/payouts/multi-currency-settlement.md) or by funding your [financial account](https://docs.stripe.com/treasury.md). After a conversion completes, the funds become instantly available in the destination currency in your balance.

A conversion happens within the payments balance or a financial account. Stripe debits the source currency, applies the mid-market exchange rate and a [conversion fee](https://docs.stripe.com/treasury/convert-funds/availability.md#supported-currencies-and-pricing), and credits the destination currency.

Use [Transfer funds](https://docs.stripe.com/treasury/transfer.md#transfer-between-financial-accounts) to move funds between financial accounts, including when the transfer involves currency conversion.

## Availability

Instant currency conversion is available in the following regions:

- AU
- CA
- CH
- EU
- GB
- LI
- NO
- SG
- US

To convert currencies you need to:

- Have [available funds](https://docs.stripe.com/treasury/convert-funds.md#available-balances-for-instant-currency-conversion) in the currency you want to convert from.
- Choose a [supported currency pair](https://docs.stripe.com/treasury/convert-funds/availability.md).

## Instantly convert currencies using the Dashboard 

You can use the Dashboard to convert funds between two currencies.

1. Go to the **Balances** > [**Convert**](https://dashboard.stripe.com/balances?action=currency-conversion).
2. On the conversion details page, select the currencies to convert between and enter the amount.
3. Click **Submit**.

## Other ways to convert

To convert funds using your API integration, or on behalf of your connected accounts, see [Convert using the API](https://docs.stripe.com/treasury/convert-funds/api.md).

To let your connected accounts convert funds in the balances embedded component or Express Dashboard, see [Currency management](https://docs.stripe.com/connect/supported-embedded-components/balances.md#currency-management).

To have agents convert funds between currencies for you, see [Treasury for agents](https://docs.stripe.com/treasury/agents.md#supported-tools).

## Balances eligible for conversion 

Instant currency conversion works with available balances (funds that have [settled into your Stripe balance](https://docs.stripe.com/payments/balances.md)). Daily automatic payouts affect the amount available for conversion. To make sure funds remain available, you can switch from daily automatic payouts to manual payouts. To keep your daily payout schedule, consider [setting a minimum balance](https://docs.stripe.com/payouts/minimum-balances-for-automatic-payouts.md) on your [Payout settings](https://dashboard.stripe.com/settings/payouts) page. Not all available funds in your payments balance may be eligible for conversion.

## Conversions between stablecoin and fiat currencies 

You can convert between supported stablecoin and fiat currencies held in a financial account. See [Stablecoin balances](https://docs.stripe.com/treasury/store-funds.md#stablecoin-balances) for details.

Converting between USD and a stablecoin balance (OUSD or USDC) doesn’t involve foreign exchange, because both OUSD and USDC are pegged to the US dollar. Any other pair involves a currency conversion at the current exchange rate.
