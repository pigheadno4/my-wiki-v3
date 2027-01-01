<!-- Source URL: https://docs.stripe.com/radar/fraudulent-website -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Fraudulent website signal

Evaluate business websites for suspicious or misleading content.

> #### Availability
> 
> You can test the API in a sandbox with any Radar plan. To use the API in live mode, you must have Radar Pro. Stripe charges a per-evaluation fee in live mode. Select your country in the documentation to see the applicable rate. If you have a Radar subscription, you get 10 or more evaluations at no additional charge. See [Pricing details](https://docs.stripe.com/radar/fraudulent-website.md#pricing-details) for more information.

The fraudulent website signal assesses whether a business’s website is deceptive or misleading. It returns a risk level and an explanation. Stripe uses an AI agent to examine the website’s branding, contact details, product claims, and payment instructions for signs of deception. It can look for public information that supports or contradicts the site’s claims. When available, the agent uses the business name and product description to assess whether the site represents the business and what it says it offers.

For example, you can use the signal to evaluate a business’s website during onboarding. You can evaluate businesses with or without an existing Stripe account.

## Risk levels 

The `risk_level` property of the `fraudulent_website` object describes how risky the website is. It has one of the following values.

| `risk_level` | Description |
| --- | --- |
| `low` | Evidence supports the website’s legitimacy, with no significant signs of fraud. |
| `normal` | Some details don’t match or Stripe couldn’t verify them. |
| `elevated` | Stripe found a serious warning sign, several smaller concerns, or major claims it couldn’t verify. |
| `highest` | Stripe found compelling evidence of deception or illicit activity. |
| `unknown` | Stripe couldn’t determine the risk because the evaluation couldn’t run or lacked essential information. |

The `additional_details.explanation` property contains an LLM-generated explanation of the assessment. For an `unknown` result, it explains why Stripe couldn’t assess the website, such as an inability to reach or inspect it. Use this explanation alongside the risk level when deciding how to handle the business.

## Request an evaluation

Use the [Account Evaluations API](https://docs.stripe.com/api/v2/signals/account-evaluations.md?api-version=preview) to request the fraudulent website signal on demand. Choose either an existing Stripe account or business data supplied directly.

### Evaluate a business with an existing account 

Provide the ID of an account you can access in `account_details.account`. Stripe uses the account’s main business URL as the starting URL:

- For a v1 Account, set [business_profile.url](https://docs.stripe.com/api/accounts/update.md#update_account-business_profile-url).
- For a v2 Account, set [defaults.profile.business_url](https://docs.stripe.com/api/v2/core/accounts/update.md?api-version=preview#v2_update_accounts-defaults-profile-business_url).

Stripe also retrieves available business context, such as the business name and product description.

```curl
curl -X POST https://api.stripe.com/v2/signals/account_evaluations \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account_details": {
        "account": "{{ACCOUNT_ID}}"
    },
    "requested_signals": [
        "fraudulent_website"
    ]
  }'
```

### Evaluate a business without an existing account 

Provide `account_details.data` with the required [defaults.profile.business_url](https://docs.stripe.com/api/v2/signals/account-evaluations/create.md?api-version=preview#v2_create_signals_account_evaluations-account_details-data-defaults-profile-business_url). You can also supply the following optional business context:

- [defaults.profile.product_description](https://docs.stripe.com/api/v2/signals/account-evaluations/create.md?api-version=preview#v2_create_signals_account_evaluations-account_details-data-defaults-profile-product_description): A description of the business’s products or services.
- [defaults.profile.doing_business_as](https://docs.stripe.com/api/v2/signals/account-evaluations/create.md?api-version=preview#v2_create_signals_account_evaluations-account_details-data-defaults-profile-doing_business_as): The business’s trading name.
- [identity.business_details.registered_name](https://docs.stripe.com/api/v2/signals/account-evaluations/create.md?api-version=preview#v2_create_signals_account_evaluations-account_details-data-identity-business_details-registered_name): The registered business name, used when you don’t supply a doing-business-as name.

This context helps Stripe assess the website. Replace the example values with the business you want to evaluate.

```curl
curl -X POST https://api.stripe.com/v2/signals/account_evaluations \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account_details": {
        "data": {
            "defaults": {
                "profile": {
                    "business_url": "https://example.com",
                    "product_description": "Furniture and home decor",
                    "doing_business_as": "Kavholm"
                }
            },
            "identity": {
                "business_details": {
                    "registered_name": "Kavholm"
                }
            }
        }
    },
    "requested_signals": [
        "fraudulent_website"
    ]
  }'
```

## Receive asynchronous results 

Stripe evaluates the website asynchronously. Most evaluations complete within a few minutes, but some take longer. Listen for these events on your [event destination](https://docs.stripe.com/events/how-events-work.md), and [verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before processing them:

- [v2.signals.account_signal.fraudulent_website_ready](https://docs.stripe.com/api/v2/signals/account-signals/event-types.md?api-version=preview#v2_account_signals_event_types-v2.signals.account_signal.fraudulent_website_ready): The fraudulent website signal is ready. The event’s `related_object.id` identifies the account signal (`acctsig_...`).
- [v2.signals.account_evaluation.complete](https://docs.stripe.com/api/v2/signals/account-evaluations/event-types.md?api-version=preview#v2_signals_account_evaluations_event_types-v2.signals.account_evaluation.complete): All requested signals are complete. This event also applies when `fraudulent_website` is the only requested signal, as in this guide. Its `related_object.id` identifies the account evaluation (`acctevl_...`).

These are [thin events](https://docs.stripe.com/events/how-events-work.md#thin-events). Retrieve the related resource to read the result. The event ID itself isn’t a signal or evaluation ID.

### Retrieve the signal

Replace `{{ACCOUNT_SIGNAL_ID}}` with `related_object.id` from the `v2.signals.account_signal.fraudulent_website_ready` event before running the request. The response examples in this guide use illustrative IDs, not IDs you can retrieve.

```curl
curl https://api.stripe.com/v2/signals/account_signals/{{ACCOUNT_SIGNAL_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

```json
{
  "id": "acctsig_61UDQe5wRb3w1JgCP16UDQb80xSQmM6vEqeUAlKES",
  "object": "v2.signals.account_signal",
  "type": "fraudulent_website",
  "account_details": {
    "account": "acct_1T42eHAZTJIN1MEb"
  },
  "account_evaluation": "acctevl_61UDQe5wRb3w1JgCP16UDQb80xSQmM6vEqeUAlKES",
  "created": "2026-02-26T00:43:28.000Z",
  "fraudulent_website": {
    "risk_level": "elevated",
    "additional_details": {
      "explanation": "The website contains several indicators of potential fraud: product listings use vague descriptions inconsistent with industry norms, the contact page lacks a verifiable address, and images appear to be stock photos presented as original product photos."
    }
  }
}
```

### Retrieve the evaluation

Replace `{{ACCOUNT_EVALUATION_ID}}` with `related_object.id` from the `v2.signals.account_evaluation.complete` event, or the evaluation’s `id` from the creation response, before running the request. While the evaluation is pending, `pending_signals` includes `fraudulent_website`. After completion, `evaluated_signals.fraudulent_website` contains the result and its signal ID in `signal`, and `pending_signals` is empty for this request. Retrieval doesn’t start another evaluation.

```curl
curl https://api.stripe.com/v2/signals/account_evaluations/{{ACCOUNT_EVALUATION_ID}} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

```json
{
  "id": "acctevl_61UDQe5wRb3w1JgCP16UDQb80xSQmM6vEqeUAlKES",
  "object": "v2.signals.account_evaluation",
  "account_details": {
    "account": "acct_1T42eHAZTJIN1MEb"
  },
  "requested_signals": ["fraudulent_website"],
  "pending_signals": [],
  "evaluated_signals": {
    "fraudulent_website": {
      "signal": "acctsig_61UDQe5wRb3w1JgCP16UDQb80xSQmM6vEqeUAlKES",
      "evaluated_at": "2026-02-26T00:43:28.000Z",
      "risk_level": "elevated",
      "additional_details": {
        "explanation": "The website contains several indicators of potential fraud: product listings use vague descriptions inconsistent with industry norms, the contact page lacks a verifiable address, and images appear to be stock photos presented as original product photos."
      }
    }
  }
}
```

You can retrieve a fraudulent website signal for up to 180 days after Stripe creates the signal, and an evaluation for up to 180 days after Stripe creates the evaluation.

## Test in a sandbox 

You can request the fraudulent website signal in a sandbox and receive a deterministic result without waiting for a real website crawl. Use one of the reserved test URLs as the `business_url` in your evaluation request.

| URL | `risk_level` result |
| --- | --- |
| `https://fraudulent-website.test/low` | `low` |
| `https://fraudulent-website.test/normal` | `normal` |
| `https://fraudulent-website.test/elevated` | `elevated` |
| `https://fraudulent-website.test/highest` | `highest` |
| `https://fraudulent-website.test/unknown` | `unknown` |
| Any other URL | `normal` (standard mock response) |

Reserved test URLs only work in a sandbox, and live mode always performs a real website evaluation. Use a sandbox API key and pass a reserved test URL as `business_url` in `account_details.data`. They test your handling of results, not real website content or live-mode completion times.

```curl
curl -X POST https://api.stripe.com/v2/signals/account_evaluations \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account_details": {
        "data": {
            "defaults": {
                "profile": {
                    "business_url": "https://fraudulent-website.test/highest"
                }
            }
        }
    },
    "requested_signals": [
        "fraudulent_website"
    ]
  }'
```

This example produces a signal with a `highest` risk level. [Retrieve the result](https://docs.stripe.com/radar/fraudulent-website.md#website-webhook-event) to confirm it, then repeat with the other reserved URLs to test each outcome.

## Pricing details 

To use the API in live mode, you must have Radar Pro. If you have a Radar subscription, your plan includes monthly evaluations at no additional charge. Select your country in the documentation to see the applicable per-evaluation rate for requests beyond your included monthly evaluations.

Each evaluation request beyond the included monthly evaluations costs 110.72 JPY.

The subscription prices in the following table are in USD.

| Tier | Direct subscription price (per month) | Platform subscription price (per month) | Evaluations included at no additional charge (per month) |
| --- | --- | --- | --- |
| 1 | 20 USD | 70 USD | 10 |
| 2 | 49 USD | 245 USD | 40 |
| 3 | 96 USD | 575 USD | 100 |
| 4 | 237 USD | 2,600 USD | 300 |
| 5 | 940 USD | 5,650 USD | 1,000 |
