<!-- Source URL: https://docs.stripe.com/radar/customer-account-evaluations -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Customer account evaluations

Get risk evaluations for account registration and login events using the Customer Account Evaluations API.

> #### Availability
> 
> You can use the Account Evaluations API in a sandbox with any Radar plan. To use the API in live mode, you must have Radar Pro or a Radar Pro trial.

The [Account Evaluations API](https://docs.stripe.com/api/v2/signals/account-evaluations.md?api-version=preview) provides risk intelligence for your registration and login flows to detect multi-accounting patterns and suspicious account sharing:

You can retrieve account evaluations for up to 90 days after creation.

- **No payment collection required**: Evaluate risk during registration and at login, before collecting any payment information.
- **Get risk scores earlier**: Apply decision signals earlier in your workflow to get risk scores sooner (login or registration) than you can from a payment. This can help you make informed decisions about allowing or blocking account access where service abuse is suspected.

### Multi-account abuse 

The `user_multi_accounting` signal identifies whether a single fraudulent actor is registering multiple accounts to abuse your service.

### Account sharing abuse 

The `user_account_sharing` signal identifies whether a single user account is being used simultaneously in multiple locations.

## Account evaluation lifecycle

To request an account evaluation to detect abuse:

1. On the client side, use [Stripe.js](https://docs.stripe.com/sdks/stripejs-react.md) to create a [Radar Session](https://docs.stripe.com/radar/radar-session.md) that captures device metadata, then send the session token to your server.
2. [Create a customer](https://docs.stripe.com/api/customers/create.md) (or use an existing `Customer` object). Reference this customer as `account_details.customer` in the evaluation request. If you can’t create one at registration time, see [Entityless evaluations](https://docs.stripe.com/radar/customer-account-evaluations.md#entityless-evaluations).
3. Request an `AccountEvaluation` when customers register or log in.
4. After the customer registers or logs in, report the outcome to Stripe to improve future evaluations.

The following diagram shows the high-level interactions between you (the business), Stripe, and your end customer at registration time.

A diagram showing the Account Evaluations API sequence of interactions for a registration flow. (See full diagram at https://docs.stripe.com/radar/customer-account-evaluations)

```text
[Customer] -- Initiates registration --> [Client app]
[Client app] -- Create Radar Session --> [Stripe API]
[Stripe API] -- radar_session token --> [Client app]
[Client app] -- Registration data + radar_session --> [Business backend]
[Business backend] -- Create Customer --> [Stripe API]
[Stripe API] -- Customer object --> [Business backend]
[Business backend] -- Request account evaluation --> [Stripe API]
[Stripe API] -- Evaluated signals (score + risk_level) --> [Business backend]
[Business backend] -- Use scores to decide --> [Business backend]
[Business backend] -- Allow/block registration --> [Client app]
[Business backend] -- Report decision --> [Stripe API]
```

## Create a Radar Session

Before requesting an account evaluation, you must capture device metadata from the client using Stripe.js. Pass the [Radar Session](https://docs.stripe.com/radar/radar-session.md) token from the response to your server to use it in the account evaluation request.

> Radar Sessions expire shortly after creation. Create the session as close to submitting the evaluation as possible to avoid a timeout.

### If session creation fails or times out 

If `stripe.createRadarSession()` fails or times out (for example, due to an ad blocker or network error), you can still request an evaluation by passing the user’s IP address using `client_details.data` instead of `client_details.radar_session`. You can also include `user_agent` and `referrer` to improve signal quality. For `referrer`, use `document.referrer` from the client if available.

```curl
curl -X POST https://api.stripe.com/v2/signals/account_evaluations \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-10-28.preview" \
  --json '{
    "account_details": {
        "customer": "cus_****"
    },
    "requested_signals": [
        "user_multi_accounting"
    ],
    "account_activity_details": {
        "data": {
            "type": "registration_attempt",
            "registration_attempt": {
                "client_details": {
                    "data": {
                        "ip": "203.0.113.42",
                        "user_agent": "Mozilla/5.0 ...",
                        "referrer": "https://example.com/signup"
                    }
                }
            }
        }
    }
  }'
```

An IP-only evaluation produces less accurate scores than a full Radar Session because it lacks device-level signals. When possible, resolve the root cause of session creation failures rather than relying on this fallback long-term. See [Radar Session troubleshooting](https://docs.stripe.com/radar/radar-session.md) for more information.

## Create an AccountEvaluation

After you create a [Radar Session](https://docs.stripe.com/radar/radar-session.md) to capture device metadata, request an [AccountEvaluation](https://docs.stripe.com/api/v2/signals/account-evaluations/create.md) to get risk signals from Stripe. Include the registration or login activity in the same request through `account_activity_details`, so Stripe can evaluate the signal and record the activity in a single call.

To send registration and login events without requesting a risk score, see [Customer account activity](https://docs.stripe.com/radar/customer-account-activity.md).

### Registration flow

Request the `user_multi_accounting` signal to evaluate new user registrations. Reference an existing `Customer` in `account_details.customer`. To ensure accurate fraud detection, preserve the customer ID to use in future payment requests.

```curl
curl -X POST https://api.stripe.com/v2/signals/account_evaluations \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-10-28.preview" \
  --json '{
    "account_details": {
        "customer": "cus_****"
    },
    "requested_signals": [
        "user_multi_accounting"
    ],
    "account_activity_details": {
        "data": {
            "type": "registration_attempt",
            "registration_attempt": {
                "client_details": {
                    "radar_session": "rse_****"
                }
            }
        }
    }
  }'
```

### Login flow

Request the `user_account_sharing` signal to evaluate user login attempts and detect account sharing patterns. Use the same customer ID that you created during registration.

```curl
curl -X POST https://api.stripe.com/v2/signals/account_evaluations \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-10-28.preview" \
  --json '{
    "account_details": {
        "customer": "cus_****"
    },
    "requested_signals": [
        "user_account_sharing"
    ],
    "account_activity_details": {
        "data": {
            "type": "login_attempt",
            "login_attempt": {
                "client_details": {
                    "radar_session": "rse_****"
                }
            }
        }
    }
  }'
```

> `user_multi_accounting` and `user_account_sharing` evaluate synchronously. The score is returned inline in `evaluated_signals` on the create response, with an empty `pending_signals` array. You don’t need to wait for a webhook event or poll the [AccountEvaluation](https://docs.stripe.com/api/v2/signals/account-evaluations/retrieve.md) before acting.

### Risk signals

Stripe returns risk signals in the response based on the evaluation type. Use these signals to make informed decisions about allowing or blocking the action.

| Evaluation type | Signal requested | Description |
| --- | --- | --- |
| `registration_attempt` | `user_multi_accounting` | Risk that the same end customer is registering multiple times |
| `login_attempt` | `user_account_sharing` | Risk that the same account is being used from multiple locations simultaneously |

### Score interpretation

Each signal returns a `score` from 0 to 100 and a corresponding `risk_level` that categorizes the score into a qualitative band. Use the `risk_level` to make quick decisions, or use the raw `score` for fine-grained control.

| Risk level | Score range | Description |
| --- | --- | --- |
| `highest` | 75–100 | Indicates a high risk of abuse. Consider blocking or requiring additional verification. |
| `elevated` | 65–74 | Indicates an elevated risk of abuse. Consider applying additional friction or review. |
| `normal` | 0–64 | Indicates typical risk. No additional action recommended. |

### Entityless evaluations 

If you can’t create a `Customer` or `Account` object for your architecture at registration time, pass `account_details.data.contact_email` instead of `account_details.customer` or `account_details.account`.

> Use a `Customer` or `Account` object whenever possible. It helps Stripe make more accurate risk assessments over time.

Because Stripe has no ID to look up prior activity for an entityless request, you must include the current registration or login attempt (with its `client_details`) in the same request through `account_activity_details`. Stripe can’t fall back to a previously reported activity like it can for a `Customer` or `Account`.

#### Example of an entityless registration flow

```curl
curl -X POST https://api.stripe.com/v2/signals/account_evaluations \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-10-28.preview" \
  --json '{
    "account_details": {
        "data": {
            "contact_email": "jenny.rosen@example.com"
        }
    },
    "requested_signals": [
        "user_multi_accounting"
    ],
    "account_activity_details": {
        "data": {
            "type": "registration_attempt",
            "registration_attempt": {
                "client_details": {
                    "radar_session": "rse_****"
                }
            }
        }
    }
  }'
```

## Report outcome

After you act on an account evaluation, report the outcome back to Stripe so Stripe can improve future evaluations for your account.

Create an `AccountActivity` with a `*_decision` type, referencing the `AccountEvaluation` you’re reporting on:

```curl
curl -X POST https://api.stripe.com/v2/signals/account_activities \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-10-28.preview" \
  --json '{
    "account_details": {
        "customer": "cus_****"
    },
    "account_evaluation": "acctevl_****",
    "type": "registration_decision",
    "registration_decision": {
        "status": "blocked"
    }
  }'
```

### Status values

| Status | When to use | Example |
| --- | --- | --- |
| `allowed` | You allowed the registration or login to proceed without restrictions. | A user registers and receives full access to your platform. |
| `restricted` | You allowed the registration or login to proceed, but applied restrictions based on the risk signal. | A new account gains access but receives fewer promotional credits, is placed on a probationary tier, or has limited access to certain features until additional verification. |
| `blocked` | You blocked the registration or login entirely. The user wasn’t granted access. | A registration attempt is rejected outright, and the user can’t create an account. |

Reporting outcomes trains Stripe’s models to better distinguish abusive from legitimate behavior on your platform.

## Test your integration

Use a `Customer` with one of the following test email addresses in your account evaluation requests to simulate specific risk scores in a sandbox:

| Email address | Risk level | Score |
| --- | --- | --- |
| `high_scoring_email@example.com` | `highest` | 80 |
| `elevated_scoring_email@example.com` | `elevated` | 65 |
| `normal_scoring_email@example.com` | `normal` | 20 |

## Reuse the customer for payments

When creating payments, you must use the same customer ID that you used for the account evaluation. This connects registration, login, and payment activity for the same customer, which improves risk assessment accuracy.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1000 \
  -d currency=usd \
  --data-urlencode "customer=cus_****" \
  --data-urlencode "payment_method=pm_****" \
  -d confirm=true
```

> The `customer` parameter at the time of payment must match the customer ID used when creating the `AccountEvaluation`.

## Review results in the Dashboard 

After you start sending evaluations, use the [Radar overview](https://dashboard.stripe.com/radar) to monitor customer account abuse. Under **Customer account fraud**, select **Multi-accounting abuse signups** to review registrations. Select **Account-sharing abuse logins** to review sign-ins.

> Evaluations can take up to 2 days to appear in the **Customer account fraud** section. To view the most recent evaluations, go to [Multi-accounting abuse signups](https://dashboard.stripe.com/radar/multi-accounting-abuse). For account-sharing results, go to [Account-sharing abuse logins](https://dashboard.stripe.com/radar/account-sharing-abuse).

Select a date range, then filter evaluations by score, abuse reason, reported outcome, email address, or customer ID. The chart shows the distribution of evaluation scores over time, and the table shows the evaluations that match your filters. Select a customer ID to view the customer’s details.

Use the summary metrics to review the results:

| Metric | Meaning |
| --- | --- |
| **Multi-accounting abuse rate** or **Account-sharing abuse rate** | The percentage of evaluations that Stripe identifies as abuse during the selected period. Without a reported outcome filter, this metric includes all evaluations in the period and doesn’t change when you filter by score, abuse reason, email, or customer ID. With a reported outcome filter, it includes only evaluations that match your filters. |
| **Reported outcome rate** | The percentage of matching evaluations for which you reported an outcome to Stripe, including allowed, restricted, and blocked outcomes. |

Check the integration health indicator for missing customer email addresses, Radar Sessions, or IP addresses. Hover over the indicator to view issues detected in the past seven days. To improve evaluation quality, provide the missing data and [report the outcomes](https://docs.stripe.com/radar/customer-account-evaluations.md#report-outcome) of your decisions.

### Understand abuse reasons 

Abuse reasons describe patterns associated with an evaluation. Use them with the score to investigate results and filter evaluations in the Dashboard. An abuse reason alone doesn’t confirm abuse, and an evaluation can have multiple reasons or no reason.

| Abuse reason | Meaning | Available for |
| --- | --- | --- |
| **Email reuse** | The same email address was used to register multiple customer accounts with your business in the past seven days. | Multi-accounting abuse |
| **IP reuse** | The same IP address was used to register multiple customer accounts with your business in the past seven days. Customers can share an IP address when using the same network. | Multi-accounting abuse |
| **Device fingerprint reuse** | The same device was used to register multiple customer accounts with your business in the past seven days. | Multi-accounting abuse |
| **Disposable email** | The customer’s email address uses a domain associated with a disposable email service. | Multi-accounting abuse and account-sharing abuse |

Account-sharing evaluations support only the **Disposable email** reason. An empty abuse reason doesn’t indicate that an evaluation has no risk. Use the account-sharing score to assess the result.
