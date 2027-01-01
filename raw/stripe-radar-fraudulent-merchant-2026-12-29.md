<!-- Source URL: https://docs.stripe.com/radar/fraudulent-merchant -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Fraudulent merchant signal

Detect connected accounts engaging in fraudulent activity.

> #### Availability
> 
> The fraudulent merchant signal is available on Radar Standard and higher plans, but what information is available depends on your Radar plan.

Use the fraudulent merchant signal to assess fraud risk for connected accounts on your [Stripe Connect](https://docs.stripe.com/connect.md) platform or marketplace. This signal is available for connected accounts where your platform is responsible for losses. Connected accounts where Stripe is responsible for losses aren’t eligible.

To generate the signal, Stripe machine learning models analyze patterns across the Stripe network, including bank account information, business details, transaction activity, disputes, and relationships with other accounts.

## Risk levels 

Each signal returns a `risk_level`. On Radar Plus and Radar Pro, the signal also includes a `probability` score with a value between 0 and 100.

| Risk level | Description |
| --- | --- |
| `highest` | At least a 90% probability that the account is fraudulent. |
| `elevated` | At least a 50% probability that the account is fraudulent. |
| `normal` | A low probability that the account is fraudulent. |
| `unknown` | The risk level couldn’t be determined. |

## Indicators 

Indicators are available on Radar Plus and Radar Pro. Each indicator includes an `explanation` of its contribution to the risk assessment and an `impact`.

| Impact | Contribution to the probability that the account is fraudulent |
| --- | --- |
| `decrease` | Lowers the probability. |
| `neutral` | Doesn’t change the probability. |
| `slight_increase` | Slightly raises the probability. |
| `strong_increase` | Significantly raises the probability. |

| Indicator | Description |
| --- | --- |
| `bank_account` | The bank account matches a previously detected fraudulent account. |
| `business_information_and_account_activity` | We detected a spike in the average order value or payment volume, or suspicious business details. |
| `disputes` | We detect a spike in disputes. |
| `failures` | We detect a spike in payment failures. |
| `geolocation` | We detect account activity in a country that differs from the business location or that’s in a high-risk region. |
| `other` | The indicator type isn’t supported in the current API version. |
| `other_related_accounts` | The account is connected to a previously detected fraudulent account. |
| `other_transaction_activity` | We detect unusual transaction patterns, such as spikes in volume or order value. |
| `owner_email` | The email address uses a suspicious domain or doesn’t match the business URL. |

## When Stripe evaluates accounts 

Stripe starts evaluating a connected account after you create it and it completes onboarding. Expect the first signal within a couple of minutes after that.

Stripe continues to assess the account as activity occurs. Various account activity can lead to a new evaluation. Stripe creates a new signal only when an evaluation changes the risk assessment enough to warrant an update. Signals don’t arrive on a fixed schedule.

Retrieving or listing signals returns the stored signal and doesn’t trigger a new evaluation. To find out when a new signal is available, listen for the event described in the next section.

## Listen for a new fraudulent merchant signal 

Stripe evaluates the fraudulent merchant signal automatically. You don’t request it on demand. Listen for [v2.signals.account_signal.fraudulent_merchant_ready](https://docs.stripe.com/api/v2/signals/account-signals/event-types.md?api-version=preview#v2_account_signals_event_types-v2.signals.account_signal.fraudulent_merchant_ready) event notifications on your [event destination](https://docs.stripe.com/events/how-events-work.md) when a fraud signal is created. [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before processing each event.

This is a thin event. Use the signal ID from the event’s `related_object.id` to retrieve the related signal. Replace `{{ACCOUNT_SIGNAL_ID}}` with that ID before running the request.

```curl
curl https://api.stripe.com/v2/signals/account_signals/{{ACCOUNT_SIGNAL_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

```json
{
  "id": "acctsig_61UDQe5wRb3w1JgCP16UDQb80xSQmM6vEqeUAlKES",
  "object": "v2.signals.account_signal",
  "type": "fraudulent_merchant",
  "account_details": {
    "account": "acct_1T42eHAZTJIN1MEb"
  },
  "created": "2026-02-26T00:43:28.000Z",
  "fraudulent_merchant": {
    "risk_level": "elevated",
    "probability": "53.75",
    "additional_details": {
      "indicators": [
        {
          "indicator": "owner_email",
          "impact": "slight_increase",
          "explanation": "This account shares a matching owner email with at least 1 suspicious account found in the Stripe network."
        },
        {
          "indicator": "geolocation",
          "impact": "slight_increase",
          "explanation": "There are mismatches between the merchant country (CA), bank country (CA), and login country (MA), as well as between bank country and login country."
        }
      ]
    }
  },
  "livemode": true
}
```

`probability` and `additional_details.indicators` are only present on Radar Plus and Radar Pro, and they’re absent when the risk level is `unknown`. Indicators are only available when `risk_level` is `elevated` or `highest`.

## List signals for an account 

Use the [Account Signals API](https://docs.stripe.com/api/v2/signals/account-signals.md?api-version=preview) to list the latest signals for an account. This returns only the most recent signal per requested type.

You can retrieve a signal for up to 180 days after the signal was created. List requests omit signals outside this retention window.

Before running the example, replace `{{CONNECTED_ACCOUNT_ID}}` with a real connected account ID that your API key can access in the same sandbox or live environment. If you run the example in Workbench, edit the placeholder before executing the request.

```curl
curl -G https://api.stripe.com/v2/signals/account_signals \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d "account_details[account]={{CONNECTED_ACCOUNT_ID}}" \
  -d "type[0]=fraudulent_merchant"
```

```json
{
  "data": [
    {
      "id": "acctsig_61UDQe5wRb3w1JgCP16UDQb80xSQmM6vEqeUAlKES",
      "object": "v2.signals.account_signal",
      "type": "fraudulent_merchant",
      "account_details": {
        "account": "acct_1T42eHAZTJIN1MEb"
      },
      "created": "2026-02-26T00:43:28.000Z",
      "fraudulent_merchant": {
        "risk_level": "elevated",
        "probability": "53.75",
        "additional_details": {
          "indicators": [
            {
              "indicator": "owner_email",
              "impact": "slight_increase",
              "explanation": "This account shares a matching owner email with at least 1 suspicious account found in the Stripe network."
            }
          ]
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

In a sandbox, you can trigger a `fraudulent_merchant` signal without waiting for a real risk evaluation. Use a connected account where your platform is responsible for losses. Append a suffix to the account’s business name. The field depends on whether you use Accounts v1 or Accounts v2. Stripe detects the suffix, creates the signal, and sends the webhook.

| Suffix | `risk_level` result |
| --- | --- |
| `_fraudulent_merchant:normal` | `normal` |
| `_fraudulent_merchant:elevated` | `elevated` |
| `_fraudulent_merchant:highest` | `highest` |

#### Accounts v1

Append the suffix to [business_profile.name](https://docs.stripe.com/api/accounts/update.md#update_account-business_profile-name).

```curl
curl https://api.stripe.com/v1/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  --data-urlencode "business_profile[name]=My Test Business_fraudulent_merchant:highest"
```

#### Accounts v2

Append the suffix to [defaults.profile.doing_business_as](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=preview#v2_update_accounts-defaults-profile-doing_business_as).

```curl
curl -X POST https://api.stripe.com/v2/core/accounts/{{CONNECTED_ACCOUNT_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "defaults": {
        "profile": {
            "doing_business_as": "My Test Business_fraudulent_merchant:highest"
        }
    }
  }'
```

> Suffixes only work in a sandbox, and only one can be active on an account at a time.

## Take action on connected accounts

You can respond to the fraudulent merchant signals that you receive for a connected account using the [Radar](https://docs.stripe.com/radar.md) tools. See the list of [available actions](https://docs.stripe.com/radar/account-fraud-prevention.md#take-action).
