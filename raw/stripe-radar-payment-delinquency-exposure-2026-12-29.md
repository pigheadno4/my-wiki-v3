<!-- Source URL: https://docs.stripe.com/radar/payment-delinquency-exposure -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Payment delinquency exposure

Estimate the dollar amount at risk if a connected account becomes delinquent.

The payment delinquency exposure signal estimates the financial exposure if a connected account becomes delinquent. It quantifies the dollar amount at risk from disputes and refunds in the event of a business credit delinquency.

### Get early access to the payment delinquency exposure signal.

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/radar/payment-delinquency-exposure" \
  -d '{"email": "EMAIL", "preview": "merchant_risk_tooling_beta_preview"}'
```

## Retrieve exposure signals

Use the [Account Signals API](https://docs.stripe.com/api/v2/signals/account-signals.md?api-version=preview) to retrieve the exposure signal for a connected account. The response includes the estimated exposure amount and additional details about how it was calculated.

## Sample exposure response 

When you [retrieve an exposure signal](https://docs.stripe.com/api/v2/signals/account-signals/retrieve.md?api-version=preview), the response includes a `payment_delinquency_exposure` object. This example shows an estimated exposure of 582.78 USD.

```json
{
  "id": "acctsig_test_61V81JOCSi9hrTbHx16V80qk0OSQPg3x5z1Ybp1NIPoG",
  "object": "v2.signals.account_signal",
  "type": "payment_delinquency_exposure",
  "account_details": {
    "account": "acct_1T42eHAZTJIN1MEb"
  },
  "created": "2026-02-26T00:43:28.000Z",
  "payment_delinquency_exposure": {
    "additional_details": {
      "gross_exposure_amount": {
        "currency": "usd",
        "value": "79833"
      },
      "loss_given_default_in_percentages": 73,
      "predicted_dispute_window_in_days": 44
    },
    "exposure_amount": {
      "currency": "usd",
      "value": "58278"
    }
  },
  "livemode": true
}
```

The `id` identifies the signal, and `account_details.account` identifies the connected account. The `type` identifies this as a `payment_delinquency_exposure` signal.

Within `payment_delinquency_exposure`:

- `exposure_amount`: The estimated amount at risk if the account becomes delinquent. In this example, it’s 582.78 USD.
- `additional_details.gross_exposure_amount`: The total trailing payment volume still at risk of a dispute or refund, before applying loss given default. In this example, it’s 798.33 USD.
- `additional_details.loss_given_default_in_percentages`: The percentage of gross exposure expected to become a loss if the account becomes delinquent. In this example, it’s 73%.
- `additional_details.predicted_dispute_window_in_days`: The estimated number of days between a charge and a potential dispute. In this example, it’s 44 days.

Each amount includes a `currency` code and a `value` in that currency’s minor unit. For `usd`, the value is in cents, so `"58278"` represents 582.78 USD. The following section explains how Stripe calculates these estimates.

## How Stripe calculates exposure 

The Stripe exposure model estimates the dollar-at-risk using concepts borrowed from financial credit models. The formula is:

`Payment delinquency exposure = Gross exposure × Loss given default`

The signal returns the final estimate in the `exposure_amount` field. The components that feed into it are available in `additional_details`.

### Gross exposure

Gross exposure (`additional_details.gross_exposure_amount`) is the total trailing payment volume still at risk of a dispute or refund. It’s calculated as:

`Gross exposure = Trailing payment volume × Predicted dispute window distribution`

### Predicted dispute window

The predicted dispute window (`additional_details.predicted_dispute_window_in_days`) is the estimated number of days between a charge and a potential dispute:

`Predicted dispute window = Dispute date − Charge date`

Stripe uses historical dispute data to calculate the predicted dispute window distribution for each business and applies that distribution as weights to trailing processing volume when aggregating to gross exposure.

### Loss given default

Loss given default (`additional_details.loss_given_default_in_percentages`) is the percentage of gross exposure that’s expected to actually be disputed or refunded and materialize as a loss in the event of delinquency, given as a value between 0% and 100%:

`Loss given default = % of Gross exposure that turns into a loss`

## Listen for a new payment delinquency exposure signal 

Listen for [v2.signals.account_signal.payment_delinquency_exposure_ready](https://docs.stripe.com/api/v2/signals/account-signals/event-types.md?api-version=preview#v2_account_signals_event_types-v2.signals.account_signal.payment_delinquency_exposure_ready) event notifications when a payment delinquency exposure signal is ready. This is a thin event: `data` is always `{}`. Use `related_object.id` to [retrieve the signal](https://docs.stripe.com/api/v2/signals/account-signals/retrieve.md?api-version=preview), replacing the example ID with the ID from the event.

[Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before processing events, and follow the [best practices for managing API keys](https://docs.stripe.com/keys-best-practices.md).

```curl
curl https://api.stripe.com/v2/signals/account_signals/acctsig_test_61V81JOCSi9hrTbHx16V80qk0OSQPg3x5z1Ybp1NIPoG \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

```json
{
  "id": "acctsig_test_61V81JOCSi9hrTbHx16V80qk0OSQPg3x5z1Ybp1NIPoG",
  "object": "v2.signals.account_signal",
  "type": "payment_delinquency_exposure",
  "account_details": {
    "account": "acct_1T42eHAZTJIN1MEb"
  },
  "created": "2026-02-26T00:43:28.000Z",
  "payment_delinquency_exposure": {
    "additional_details": {
      "gross_exposure_amount": {
        "currency": "usd",
        "value": "79833"
      },
      "loss_given_default_in_percentages": 73,
      "predicted_dispute_window_in_days": 44
    },
    "exposure_amount": {
      "currency": "usd",
      "value": "58278"
    }
  },
  "livemode": true
}
```

## List signals for an account 

Use the Account Signals API to [list signals for a connected account](https://docs.stripe.com/api/v2/signals/account-signals/list.md?api-version=preview). Set `type` to `["payment_delinquency_exposure"]` to retrieve its latest exposure signal. By default, the API returns only the most recent signal per requested type. For an example of an individual signal, see the [sample exposure response](https://docs.stripe.com/radar/payment-delinquency-exposure.md#exposure-response).

```curl
curl -G https://api.stripe.com/v2/signals/account_signals \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d "account_details[account]={{CONNECTED_ACCOUNT_ID}}" \
  -d "type[0]=payment_delinquency_exposure"
```

```json
{
  "data": [
    {
      "id": "acctsig_test_61V81JOCSi9hrTbHx16V80qk0OSQPg3x5z1Ybp1NIPoG",
      "object": "v2.signals.account_signal",
      "type": "payment_delinquency_exposure",
      "account_details": {
        "account": "acct_1T42eHAZTJIN1MEb"
      },
      "created": "2026-02-26T00:43:28.000Z",
      "payment_delinquency_exposure": {
        "additional_details": {
          "gross_exposure_amount": {
            "currency": "usd",
            "value": "79833"
          },
          "loss_given_default_in_percentages": 73,
          "predicted_dispute_window_in_days": 44
        },
        "exposure_amount": {
          "currency": "usd",
          "value": "58278"
        }
      },
      "livemode": true
    }
  ],
  "next_page_url": null,
  "previous_page_url": null
}
```

## Test in a sandbox 

In a sandbox, you can trigger a `payment_delinquency_exposure` signal without waiting for a real risk evaluation. Append a suffix to the connected account’s `business_profile.name`. Stripe detects the suffix, creates the signal, and sends the webhook.

| Suffix | Result |
| --- | --- |
| `_payment_delinquency_exposure:high` | High exposure amount |
| `_payment_delinquency_exposure:low` | Low exposure amount |

The suffix selects a test exposure amount. The signal returns an amount in `exposure_amount`, not a `high` or `low` label.

For example, [update the account’s business name](https://docs.stripe.com/api/accounts/update.md#update_account-business_profile-name) to trigger a signal with a high exposure amount.

```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  --data-urlencode "business_profile[name]=My Test Business_payment_delinquency_exposure:high"
```

> #### Test one signal at a time
> 
> Use these suffixes only in a sandbox. Only one suffix can be active on an account at a time.

## Take action on connected accounts

After you receive an exposure signal, use the available [Radar](https://docs.stripe.com/radar.md) tools to take action on your connected accounts. See the list of [available actions](https://docs.stripe.com/radar/account-fraud-prevention.md#take-action).
