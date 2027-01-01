<!-- Source URL: https://docs.stripe.com/payments/currencies/settlement-payouts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Settle in additional currencies

Learn how paying out funds in currencies other than your primary currency affects your processing fees.

If you accept payments in different currencies around the world, the fees you pay will depend on how you settle those funds to your Stripe account and pay them out to your bank account.

## Settle in your default currency

Before incoming currencies settle in your account, Stripe automatically converts them into the default currency of your home country.

If there are multiple bank accounts available for a given currency, Stripe uses the one set as `default_for_currency` for settlement and payouts.

## Settle in a different currency

You can enable or disable settlement in additional currencies from your [Dashboard’s settings](https://docs.stripe.com/payouts/multi-currency-settlement.md#enable-multi-currency-settlement).

When you settle funds to your Stripe account in a currency other than the primary currency of your Stripe account country, Stripe applies processing fees in that currency. You can see the acquiring fees for card usage in each currency on the [pricing page](https://stripe.com/pricing).

## Send payouts in local currencies

When you settle funds in a non-primary currency, Stripe charges the applicable [multi-currency settlement fee](https://docs.stripe.com/payouts/multi-currency-settlement.md#multicurrency-settlement-fees) when the funds settle, not when you pay them out. For more information on payout fees, see [Receive payouts](https://docs.stripe.com/payouts.md#payout-fees).

To receive payouts in a currency, you must attach a supported bank account whose currency matches the settlement currency in your [Dashboard’s payout settings](https://docs.stripe.com/payouts/multi-currency-settlement.md#enable-multi-currency-settlement).

If you have accumulated a balance in a currency without an associated bank account, a conversion occurs if you create a manual payout in that currency.

```curl
curl https://api.stripe.com/v1/payouts \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1000 \
  -d currency=xaf
```

As long as there are sufficient funds in the balance for the specified currency, Stripe automatically converts the funds to the default bank account’s currency.

> If you enable a currency as a settlement currency by mistake, you can pay out funds in your default currency using a manual payout, then disable the accidental settlement currency so you don’t continue to accrue funds in that currency.

## Conversions on Stripe fees 

If you incur a Stripe fee in a currency for which you don’t have a linked bank account, we automatically convert that fee to your default settlement currency at the time the fee is incurred before charging you. This conversion uses the baseline exchange rate and doesn’t incur any additional fees.

For example, suppose you’re a Stripe Billing user whose default currency is USD, and you incur a variable fee at a hypothetical rate of 0.5% when you present in a non-USD currency. If you present a subscriber’s monthly *subscription* (A Subscription represents the product details associated with the plan that your customer subscribes to. Allows you to charge the customer on a recurring basis) in EUR for 100 EUR, we convert that 0.50 EUR Stripe Billing fee to USD at the baseline exchange rate at the time of the charge at no additional conversion cost to you.

## See also

- [Payouts](https://docs.stripe.com/payouts.md)
- [Multi-currency settlement](https://docs.stripe.com/payouts/multi-currency-settlement.md)
