<!-- Source URL: https://docs.stripe.com/signals/growth-signals -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Growth signals

Use growth signals to better serve your customers.

Use the [Account Evaluations API](https://docs.stripe.com/api/v2/signals/account-evaluations.md?api-version=2026-11-18.preview) to help make decisions for eligible US-based Link customers, such as which offers to present, which support tiers or product features to provide, or whether to connect them with your sales team.

## Available signals

[User affinity](https://docs.stripe.com/signals/growth-signals/user-affinity.md): Estimates how favorably a US-based Link customer views your products and services.

[User buyer classification](https://docs.stripe.com/signals/growth-signals/user-buyer-classification.md): Estimates the likelihood that a customer is purchasing on behalf of a business.

## How it works 

Identify the growth signals that match your use cases. You can request one or more signals per [Account Evaluation](https://docs.stripe.com/api/v2/signals/account-evaluations.md?api-version=2026-11-18.preview). The example below shows you how to offer an extended free trial to customers that represent businesses or have a very strong affinity to your business.

### Create an account evaluation to generate the signal

Use the [Account Evaluations API](https://docs.stripe.com/api/v2/signals/account-evaluations.md?api-version=2026-11-18.preview) to evaluate the signal for a customer. The API supports customers with or without an associated [Account](https://docs.stripe.com/api/v2/accounts.md) or [Customer](https://docs.stripe.com/api/customers/object.md) object, so you can identify the customer by account ID, customer ID, or email address.

```curl
curl -X POST https://api.stripe.com/v2/signals/account_evaluations \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-11-18.preview" \
  --json '{
    "account_details": {
        "data": {
            "contact_email": "customer_user_affinity.very_strong@example.com"
        }
    },
    "requested_signals": [
        "user_affinity",
        "user_buyer_classification"
    ]
  }'
```

The response typically includes a categorical value and a raw score for each signal requested. When you’re starting out, we recommend using the categorical value to make a decision. To refine your actions further, you can use the raw score instead.

```json
{
  "id": "acctevl_123",
  "object": "v2.signals.account_evaluation",
  "account_details": {
    "data": {
      "contact_email": "customer_user_affinity.very_strong@example.com"
    }
  },
  "requested_signals": ["user_affinity", "user_buyer_classification"],
  "pending_signals": [],
  "evaluated_signals": {
    "user_affinity": {
      "signal": "acctsig_123",
      "evaluated_at": "2026-11-20T16:00:00.000Z",
      "score": "94.0",
      "level": "very_strong"
    },
    "user_buyer_classification": {
      "signal": "acctsig_456",
      "evaluated_at": "2026-11-20T16:00:00.000Z",
      "buyer_type": "unknown",
      "buyer_type_score": null
    }
  }
}
```

### Use signals in your code

Use the signals to decide whether to present the extended free trial to the customer:

```javascript
const {evaluated_signals: signals} = await response.json();
const hasVeryStrongAffinity = signals.user_affinity?.level === 'very_strong';
const isBusinessBuyer = signals.user_buyer_classification?.buyer_type === 'business';
const trialDays = hasVeryStrongAffinity || isBusinessBuyer ? 30 : 14;
```

Before choosing other offers, review the permitted uses for [user affinity](https://docs.stripe.com/signals/growth-signals/user-affinity.md#permitted-uses) and [buyer classification](https://docs.stripe.com/signals/growth-signals/user-buyer-classification.md#permitted-uses).

### Report the marketing action using the Account Activities API

After the customer responds to your offer, report the marketing action to Stripe using the [Account Activities API](https://docs.stripe.com/api/v2/signals/account-activities.md?api-version=2026-11-18.preview).

Create an activity with type `custom_marketing_action`, and set `account_evaluation` to the ID of the evaluation that informed the action. The activity information you share helps improve the accuracy of growth signals for your business.

```curl
curl -X POST https://api.stripe.com/v2/signals/account_activities \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-11-18.preview" \
  --json '{
    "account_evaluation": "acctevl_123",
    "occurred_at": "2026-11-20T16:32:00Z",
    "type": "custom_marketing_action",
    "custom_marketing_action": {
        "description": "Extended Free Trial",
        "outcome": "succeeded",
        "properties": {
            "trial_length_days": "30"
        }
    }
  }'
```
