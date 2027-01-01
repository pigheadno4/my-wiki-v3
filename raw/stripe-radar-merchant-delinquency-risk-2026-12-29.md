<!-- Source URL: https://docs.stripe.com/radar/merchant-delinquency-risk -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Merchant delinquency risk

Identify connected accounts at risk of delinquency that might lead to negative balances.

The merchant delinquency risk signal identifies connected accounts at risk of carrying a negative balance for more than 90 days. This includes accounts that are likely to accumulate unrecoverable negative balances from disputes, refunds, or failed payouts.

### Get early access to the merchant delinquency risk signal.

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/radar/merchant-delinquency-risk" \
  -d '{"email": "EMAIL", "preview": "merchant_risk_tooling_beta_preview"}'
```

## Retrieve delinquency signals

Use the [Account Signals API](https://docs.stripe.com/api/v2/signals/account-signals.md?api-version=preview) to retrieve the delinquency signal for a connected account. The response includes the latest evaluation with a risk level and indicators to explain the risk assessment.

## Risk levels 

Each signal returns a `risk_level` with one of the following values. On Radar Plus and Radar Pro, the signal also includes a `probability` score with a value between 0 and 100.

| Risk level | Description |
| --- | --- |
| `highest` | The highest predicted risk of delinquency. |
| `elevated` | An elevated predicted risk of delinquency. |
| `normal` | A predicted risk that’s at or near the baseline. |
| `low` | A predicted risk of delinquency that’s below the baseline. |

## Indicators 

The following delinquency indicators explain which financial and behavioral factors contributed to the risk assessment.

| Indicator | Description |
| --- | --- |
| `account_balance` | The average, minimum, or maximum balances and negative balance duration. |
| `aov` | The average order value relative to the industry or account’s past history. |
| `charge_concentration` | The concentration of charge amounts, counts, and number of distinct payers. |
| `dispute_window` | The dispute window estimates and a comparison to the industry average. |
| `disputes` | The recent dispute rate and amount relative to history. |
| `exposure` | The account and industry exposure. |
| `firmographic` | The account attributes, such as country, region, or industry. |
| `lifetime_metrics` | The lifetime totals for transactions, disputes, and dispute rate. |
| `payment_processing` | The charge concentration, time between charges, and payment methods. |
| `payment_volume` | The trends for total payment volume and average payment volume. |
| `payouts` | The payout totals, comparison of instant versus regular activity, and relative trends. |
| `refunds` | The refund totals, rate, and averages. |
| `related_accounts` | The accounts sharing identifiers associated with delinquencies in the Stripe network. |
| `tenure` | The age of the account since creation. |
| `transfers` | The failed transfer counts by reason, including insufficient funds failures. |

## Listen for a new merchant delinquency signal 

Listen for [v2.signals.account_signal.merchant_delinquency_ready](https://docs.stripe.com/api/v2/signals/account-signals/event-types.md?api-version=preview#v2_account_signals_event_types-v2.signals.account_signal.merchant_delinquency_ready) event notifications when a merchant delinquency signal is ready. This is a thin event: `data` is always `{}`. Use `related_object.id` to [retrieve the signal](https://docs.stripe.com/api/v2/signals/account-signals/retrieve.md?api-version=preview), replacing the example ID with the ID from the event.

[Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before processing events, and follow the [best practices for managing API keys](https://docs.stripe.com/keys-best-practices.md).

```curl
curl https://api.stripe.com/v2/signals/account_signals/acctsig_test_61V81J1CCHhZQ3Wbw16V80qk0OSQPg3x5z1Ybp1NIY2K \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

```json
{
  "id": "acctsig_test_61V81J1CCHhZQ3Wbw16V80qk0OSQPg3x5z1Ybp1NIY2K",
  "object": "v2.signals.account_signal",
  "type": "merchant_delinquency",
  "account_details": {
    "account": "acct_1T42eHAZTJIN1MEb"
  },
  "created": "2026-02-26T00:43:28.000Z",
  "merchant_delinquency": {
    "additional_details": {
      "indicators": [
        {
          "explanation": "High dispute rate of 1.64% in the last 365 day(s). A high dispute rate may signal problems with order fulfillment.",
          "impact": "strong_increase",
          "indicator": "disputes"
        },
        {
          "explanation": "High (5) failed transfer(s) in the last 90 day(s): insufficient funds in the bank account. Frequent transfer failures suggest the merchant is having banking or operational problems that may indicate financial trouble.",
          "impact": "strong_increase",
          "indicator": "transfers"
        }
      ]
    },
    "probability": "35.2",
    "risk_level": "elevated"
  },
  "livemode": true
}
```

## List signals for an account 

Use the Account Signals API to [list signals for a connected account](https://docs.stripe.com/api/v2/signals/account-signals/list.md?api-version=preview). Set `type` to `["merchant_delinquency"]` to retrieve its latest delinquency signal. By default, the API returns only the most recent signal per requested type.

```curl
curl -G https://api.stripe.com/v2/signals/account_signals \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d "account_details[account]={{CONNECTED_ACCOUNT_ID}}" \
  -d "type[0]=merchant_delinquency"
```

```json
{
  "data": [
    {
      "id": "acctsig_test_61V81J1CCHhZQ3Wbw16V80qk0OSQPg3x5z1Ybp1NIY2K",
      "object": "v2.signals.account_signal",
      "type": "merchant_delinquency",
      "account_details": {
        "account": "acct_1T42eHAZTJIN1MEb"
      },
      "created": "2026-02-26T00:43:28.000Z",
      "merchant_delinquency": {
        "additional_details": {
          "indicators": [
            {
              "explanation": "High dispute rate of 1.64% in the last 365 day(s). A high dispute rate may signal problems with order fulfillment.",
              "impact": "strong_increase",
              "indicator": "disputes"
            },
            {
              "explanation": "High (5) failed transfer(s) in the last 90 day(s): insufficient funds in the bank account. Frequent transfer failures suggest the merchant is having banking or operational problems that may indicate financial trouble.",
              "impact": "strong_increase",
              "indicator": "transfers"
            }
          ]
        },
        "probability": "35.2",
        "risk_level": "elevated"
      },
      "livemode": true
    }
  ],
  "next_page_url": null,
  "previous_page_url": null
}
```

## Test in a sandbox 

In a sandbox, you can trigger a `merchant_delinquency` signal without waiting for a real risk evaluation. Append a suffix to the connected account’s `business_profile.name`. Stripe detects the suffix, creates the signal, and sends the webhook.

| Suffix | `risk_level` result |
| --- | --- |
| `_merchant_delinquency:low` | `low` |
| `_merchant_delinquency:normal` | `normal` |
| `_merchant_delinquency:elevated` | `elevated` |
| `_merchant_delinquency:highest` | `highest` |

For example, [update the account’s business name](https://docs.stripe.com/api/accounts/update.md#update_account-business_profile-name) to trigger a signal with a `risk_level` of `highest`.

```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  --data-urlencode "business_profile[name]=My Test Business_merchant_delinquency:highest"
```

> #### Test one signal at a time
> 
> Use these suffixes only in a sandbox. Only one suffix can be active on an account at a time.

## Take action on connected accounts

After you receive a delinquency signal, use the available [Radar](https://docs.stripe.com/radar.md) tools to take action on your connected accounts. See the list of [available actions](https://docs.stripe.com/radar/account-fraud-prevention.md#take-action).
