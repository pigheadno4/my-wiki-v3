<!-- Source URL: https://docs.stripe.com/treasury/convert-funds/api -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Currency Conversions API

Programmatically convert funds between currencies in your payments balance, a financial account, or your connected accounts' balances.

Use the [Currency Conversions API](https://docs.stripe.com/api/v2/money-management/currency-conversions.md?api-version=preview) to programmatically convert funds from one currency to another. You can convert funds held in:

- The **payments balance**: Funds collected through Stripe Payments.
- **Financial accounts:** Funds held in your Stripe Treasury [financial accounts](https://docs.stripe.com/treasury.md).
- **Connected accounts’ balances:** Funds held by connected accounts of your Connect platform.

Converted funds are available in the destination currency immediately after the conversion completes.

You can optionally use the [FX Quotes API](https://docs.stripe.com/payments/currencies/localize-prices/fx-quotes-api.md) to guarantee an exchange rate for 5 minutes.

The same [balance eligibility](https://docs.stripe.com/treasury/convert-funds.md#available-balances-for-instant-currency-conversion), [restrictions, and fees](https://docs.stripe.com/treasury/convert-funds/availability.md) apply to API conversions.

## Create a conversion

You can convert funds in your payments balance or financial account balances between currencies.

#### Payments balance

[Create a Currency Conversion](https://docs.stripe.com/api/v2/money-management/currency-conversions.md?api-version=preview) to convert funds between currencies in your payments balance.

```curl
curl -X POST https://api.stripe.com/v2/money_management/currency_conversions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Idempotency-Key: {{IDEMPOTENCY_KEY}}" \
  --json '{
    "balance_type": "payments",
    "from": {
        "amount": {
            "value": 10000,
            "currency": "eur"
        }
    },
    "to": {
        "currency": "usd"
    }
  }'
```

#### Financial account balance

[Create a Currency Conversion](https://docs.stripe.com/api/v2/money-management/currency-conversions.md?api-version=preview) to convert funds between currencies in your financial account.

```curl
curl -X POST https://api.stripe.com/v2/money_management/currency_conversions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -H "Idempotency-Key: {{IDEMPOTENCY_KEY}}" \
  --json '{
    "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
    "from": {
        "currency": "eur"
    },
    "to": {
        "amount": {
            "value": 10000,
            "currency": "usd"
        }
    }
  }'
```

### Retrieve eligible balances

You can retrieve the amounts eligible for conversion in your payments balance and in your financial account balances.

#### Payments balance

To find the amounts eligible for conversion in each currency in your payments balance, [retrieve the balance](https://docs.stripe.com/api/balance/balance_object.md?api-version=preview#balance_object-available-for_currency_conversion).

```curl
curl -G https://api.stripe.com/v1/balance \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d "include[]=available.for_currency_conversion"
```

#### Financial account balance

To find the amounts eligible for conversion in each currency in your financial accounts, [retrieve a financial account](https://docs.stripe.com/api/v2/money-management/financial-accounts/retrieve.md?api-version=preview) or [list your financial accounts](https://docs.stripe.com/api/v2/money-management/financial-accounts/list.md?api-version=preview).

```curl
curl https://api.stripe.com/v2/money_management/financial_accounts/{{FINANCIAL_ACCOUNT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

### Create a conversion with a locked exchange rate

You can lock the exchange rate for a conversion of funds in your payments balance or in your financial account balances by creating an [FX Quote](https://docs.stripe.com/api/fx_quotes.md?api-version=preview).

#### Payments balance

1. [Create an FX Quote](https://docs.stripe.com/api/fx_quotes/create.md?api-version=preview) to lock the exchange rate for a conversion for 5 minutes.

   ```curl
   curl https://api.stripe.com/v1/fx_quotes \
     -u "<<YOUR_SECRET_KEY>>:" \
     -H "Stripe-Version: 2026-12-16.preview" \
     -d "from_currencies[]=eur" \
     -d to_currency=usd \
     -d lock_duration=five_minutes \
     -d "usage[type]=currency_conversion"
   ```

2. [Create a Currency Conversion](https://docs.stripe.com/api/v2/money-management/currency-conversions/create.md?api-version=preview), providing the ID of the created FX Quote.

   ```curl
   curl -X POST https://api.stripe.com/v2/money_management/currency_conversions \
     -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
     -H "Stripe-Version: 2026-12-16.preview" \
     -H "Idempotency-Key: {{IDEMPOTENCY_KEY}}" \
     --json '{
       "balance_type": "payments",
       "from": {
           "amount": {
               "value": 10000,
               "currency": "eur"
           }
       },
       "to": {
           "currency": "usd"
       },
       "fx_quote": "{{FX_QUOTE_ID}}"
     }'
   ```

#### Financial account balance

1. [Create an FX Quote](https://docs.stripe.com/api/fx_quotes/create.md?api-version=preview) to lock the exchange rate for a conversion for 5 minutes.

   ```curl
   curl https://api.stripe.com/v1/fx_quotes \
     -u "<<YOUR_SECRET_KEY>>:" \
     -H "Stripe-Version: 2026-12-16.preview" \
     -d "from_currencies[]=eur" \
     -d to_currency=usd \
     -d lock_duration=five_minutes \
     -d "usage[type]=currency_conversion"
   ```

2. [Create a Currency Conversion](https://docs.stripe.com/api/v2/money-management/currency-conversions/create.md?api-version=preview), providing the ID of the created FX Quote.

   ```curl
   curl -X POST https://api.stripe.com/v2/money_management/currency_conversions \
     -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
     -H "Stripe-Version: 2026-12-16.preview" \
     -H "Idempotency-Key: {{IDEMPOTENCY_KEY}}" \
     --json '{
       "financial_account": "{{FINANCIAL_ACCOUNT_ID}}",
       "from": {
           "currency": "eur"
       },
       "to": {
           "amount": {
               "value": 10000,
               "currency": "usd"
           }
       },
       "fx_quote": "{{FX_QUOTE_ID}}"
     }'
   ```

## Retrieve previous conversions

You can [list](https://docs.stripe.com/api/v2/money-management/currency-conversions/list.md?api-version=preview) and [retrieve](https://docs.stripe.com/api/v2/money-management/currency-conversions/retrieve.md?api-version=preview) conversions that you’ve previously created.

#### In the payments balance

You can [list balance transactions](https://docs.stripe.com/api/balance_transactions/list.md?api-version=preview) associated with a conversion by providing its [id](https://docs.stripe.com/api/v2/money-management/currency-conversions/object.md?api-version=preview#v2_currency_conversion_object-id) as the [source](https://docs.stripe.com/api/balance_transactions/list.md?api-version=preview#balance_transaction_list-source).

#### In a Financial Account

You can [list transactions](https://docs.stripe.com/api/v2/money-management/transactions/list.md?api-version=preview) associated with a conversion by providing its [id](https://docs.stripe.com/api/v2/money-management/currency-conversions/object.md?api-version=preview#v2_currency_conversion_object-id) as the [flow](https://docs.stripe.com/api/v2/money-management/transactions/list.md?api-version=preview#v2_list_transactions-flow).

## Instant currency conversion for Connect

You can convert funds in your connected accounts’ balances by [making API requests on their behalf](https://docs.stripe.com/connect/authentication.md).

Stripe might charge the currency conversion fee to your platform, depending on the [connected account’s properties](https://docs.stripe.com/connect/direct-charges-fee-payer-behavior.md#fee-payer-behaviors). When billing the fee to a different account, Stripe converts the entire provided source amount and charges the fee separately, rather than deducting the fee from the provided amount. You can [pass your costs to connected accounts](https://docs.stripe.com/connect/cost-passthrough.md) to recover your cost or monetize your service.
