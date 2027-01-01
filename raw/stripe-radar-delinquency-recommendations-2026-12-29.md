<!-- Source URL: https://docs.stripe.com/radar/delinquency-recommendations -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Delinquency recommendations

Use recommendations from Stripe to manage delinquency risk on your connected accounts.

> #### Private preview
> 
> Delinquency recommendations are available to platforms with private-preview access.

Use the Evaluation Outcomes API to retrieve delinquency recommendations for your connected accounts. It provides the reserve configuration Stripe recommends, the signals that informed the recommendation, and the expected financial impact when Stripe can quantify it.

Use recommendations to inform your platform’s risk policies and decide whether to reserve funds, update an existing reserve, or release reserved funds. Recommendations don’t automatically change an account. Your platform decides whether and how to act.

## How delinquency recommendations work

Stripe evaluates connected accounts using their delinquency risk, payment delinquency exposure, current risk controls, and funds already reserved. Based on this evaluation and the account’s configured risk appetite, Stripe recommends setting or updating a reserve, keeping the current reserve configuration, or clearing the reserve.

The API returns each delinquency recommendation as an [evaluation outcome](https://docs.stripe.com/api/v2/risk/evaluation-outcomes/object.md?api-version=preview) with `type` set to `delinquency`. Its `delinquency` object contains the recommended reserve action, expected financial outcomes, and supporting signals.

Each delinquency recommendation is a point-in-time record. Acting on it doesn’t modify the earlier recommendation or its profitability forecast. Review the latest recommendation alongside the account’s current state before making changes.

### Evaluation frequency and cool-off period

Stripe evaluates each connected account for delinquency once per day. If further action is appropriate, Stripe recommends an action. Otherwise, it returns `maintain_current_state`.

After you take action on an account (for example by reserving funds) Stripe generally returns `maintain_current_state` for a period of time. This “cool-off” period gives the account’s risk profile time to change before Stripe recommends another action. In some cases, Stripe might recommend an action sooner. After the cool-off period ends, Stripe resumes daily evaluations.

## Retrieve a recommendation

Use the [List Evaluation Outcomes API](https://docs.stripe.com/api/v2/risk/evaluation-outcomes/list.md?api-version=preview) to find recommendations for a connected account. Filter by `account_details.account` and set `type` to `delinquency`.

The API returns results by creation time, newest first. Set `limit` to `1` to retrieve the latest matching outcome. The list also returns historical outcomes, not only the current recommendation.

```curl
curl -G https://api.stripe.com/v2/risk/evaluation_outcomes \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d "account_details[account]={{CONNECTED_ACCOUNT_ID}}" \
  -d type=delinquency \
  -d limit=1
```

You can also [retrieve an evaluation outcome](https://docs.stripe.com/api/v2/risk/evaluation-outcomes/retrieve.md?api-version=preview) by its ID:

```curl
curl https://api.stripe.com/v2/risk/evaluation_outcomes/evalout_123 \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview"
```

To receive a notification when a new delinquency evaluation is available, set up an event destination for the [v2.risk.evaluation_outcome.delinquency_ready](https://docs.stripe.com/api/v2/risk/evaluation-outcomes/event-types.md?api-version=preview) event. See [how events work](https://docs.stripe.com/events/how-events-work.md) for how to receive thin events. Because this is a thin event, use `related_object.id` to retrieve the full evaluation outcome. [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before processing events.

## Understand the recommended action

Read the `risk_reserve` object in each control whose `type` is `risk_reserve`. Its `action` describes the reserve change Stripe recommends.

| Action | Meaning |
| --- | --- |
| `update_reserve` | Set or update the account’s reserve to the configuration in `target`. This can mean increasing or decreasing an existing reserve. |
| `maintain_current_state` | Leave the current reserve configuration unchanged. If no reserve is active, don’t add one. |
| `clear_reserve` | Release reserved funds and cancel future reserves. This is different from leaving an existing reserve unchanged. |

For `update_reserve`, `target` describes the recommended reserve configuration:

| Field | Meaning |
| --- | --- |
| `percent` | The percentage of funds to reserve. |
| `release_type` | How reserved funds are released. The supported value is `rolling`. |
| `release_after_days` | The number of days after which reserved funds are released. |
| `sweep_available_funds` | Whether to reserve funds that are already available, in addition to future funds. |

For example, a target with `percent` set to `25`, `release_type` set to `rolling`, `release_after_days` set to `60`, and `sweep_available_funds` set to `true` recommends a 25% reserve with a 60-day rolling release period, covering available and future funds.

The `target` is `null` for `maintain_current_state` and `clear_reserve`.

### Existing reserves

A recommendation describes the reserve configuration to achieve, not an additional reserve to add on top of the account’s existing reserves.

Before applying it, review the account’s active reserve plans and held funds. Updating a reserve plan changes how future funds are reserved. It doesn’t change funds that the account already holds. You might also need to adjust or release existing holds to reach the recommended configuration.

### Full reserve recommendations

In rare cases, Stripe expects potential delinquency losses to exceed an account’s forecast payment revenue and recommends a 100% reserve.

A 100% reserve recommendation doesn’t require you to reject the account. Your platform might earn revenue from the account outside payments processed through Stripe. Decide how to respond based on your platform’s risk policies.

### Clear reserve recommendations

Stripe recommends `clear_reserve` when it doesn’t see enough delinquency risk to justify a reserve on the account and estimates that removing the reserve is more profitable. Compare the `baseline_outcome` and `projected_outcome` in [`business_objective`](https://docs.stripe.com/radar/delinquency-recommendations.md#compare-expected-financial-outcomes) to see the expected difference.

## Understand the supporting signals

`delinquency.supporting_signals` includes the signals used in the evaluation:

- **[Merchant delinquency risk](https://docs.stripe.com/radar/merchant-delinquency-risk.md):** Estimates the likelihood that the connected account will become delinquent. It includes a risk level and, when available, a probability.
- **[Payment delinquency exposure](https://docs.stripe.com/radar/payment-delinquency-exposure.md):** Estimates financial exposure if the account becomes delinquent.

Stripe considers these signals together with the account’s current state and the expected financial outcome of possible actions. No single signal determines the recommendation.

The inline values reflect the signals at evaluation time. Use each entry’s `signal` ID with the [Account Signals API](https://docs.stripe.com/api/v2/signals/account-signals/retrieve.md?api-version=preview) to retrieve the complete supporting signal and its additional details.

## Compare expected financial outcomes

Each delinquency recommendation’s `delinquency.business_objective` includes:

- `baseline_outcome`: Expected profitability, revenue, and losses if the account’s current reserve configuration remains unchanged.
- `projected_outcome`: Expected profitability, revenue, and losses if you apply the recommended configuration.

To understand the recommendation’s expected financial effect, subtract baseline profitability from projected profitability. For example, if baseline profitability is −3,000 USD and projected profitability is 1,000 USD, the estimated improvement is 4,000 USD. For USD, the API represents these profitability amounts in cents as `-300000` and `100000`.

These values are forecasts, not guarantees. Actual results depend on future payment activity, disputes, refunds, and losses. A forecast for the recommended configuration doesn’t describe the expected result of a different configuration that you apply.
