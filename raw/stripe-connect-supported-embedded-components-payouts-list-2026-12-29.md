<!-- Source URL: https://docs.stripe.com/connect/supported-embedded-components/payouts-list -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Payouts list

Show a filterable list of payouts.

Payouts list renders a list of payouts for the connected account.

> This component renders a subset of the UI included in the [payouts component](https://docs.stripe.com/connect/supported-embedded-components/payouts.md).

Note: The following is a preview/demo component that behaves differently than live mode usage with real connected accounts. The actual component has more functionality than what might appear in this demo component. For example, for connected accounts without Stripe dashboard access (custom accounts), no user authentication is required in production.

#### Account Sessions v1

When [creating an Account Session](https://docs.stripe.com/api/account_sessions/create.md), enable payouts list by specifying `payouts_list` in the `components` parameter.

```curl
curl https://api.stripe.com/v1/account_sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "account={{CONNECTED_ACCOUNT_ID}}" \
  -d "components[payouts_list][enabled]=true"
```

#### Account Sessions v2 [Private preview]

Account Sessions v2 is in private preview. [Request access](https://docs.stripe.com/connect/using-v2-account-sessions.md).

When [creating an Account Session](https://docs.stripe.com/api/v2/core/account-sessions/create.md?api-version=2026-11-18.preview), enable payouts list by specifying `payouts_list` in the `components` parameter.

```curl
curl -X POST https://api.stripe.com/v2/core/account_sessions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account": "{{CONNECTED_ACCOUNT_ID}}",
    "components": {
        "payouts_list": {
            "enabled": true
        }
    }
  }'
```

After creating the account session and [initializing ConnectJS](https://docs.stripe.com/connect/get-started-connect-embedded-components.md#account-sessions), you can render the payouts list component in the front end:

#### JavaScript

```js
// Include this element in your HTML
const payoutsList = stripeConnectInstance.create('payouts-list');
container.appendChild(payoutsList);
```

## Payout details

Within the payouts list, connected accounts can open [Payout details](https://docs.stripe.com/connect/supported-embedded-components/payout-details.md) by selecting a payout row.
