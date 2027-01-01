<!-- Source URL: https://docs.stripe.com/connect/supported-embedded-components/network-cost-passthrough-report -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Network cost passthrough report

Show network cost passthrough data for connected accounts.

The network cost passthrough report component displays plan-level and transaction-level views of network costs that are passed through to connected accounts. It allows you to see the breakdown of network costs associated with your connected accounts’ payment processing.

## Create an AccountSession

#### Account Sessions v1

When [creating an Account Session](https://docs.stripe.com/api/account_sessions/create.md), enable Network cost passthrough report by specifying `network_cost_passthrough_report` in the `components` parameter.

> The Network cost passthrough report component is in private preview, so the Stripe SDKs don’t include it yet. To enable it when creating an account session, use this code snippet with the Stripe beta SDK:

#### Ruby

```ruby
client = Stripe::StripeClient.new('{{sk_INSERT_YOUR_SECRET_KEY}}', stripe_version: '2023-10-16; embedded_connect_beta=v2;')
account_session = client.v1.account_sessions.create({
  account: ''{{CONNECTED_ACCOUNT_ID}}'',
  components: {
    network_cost_passthrough_report: {enabled: true}
  }
})

```

#### Account Sessions v2 [Private preview]

Account Sessions v2 is in private preview. [Request access](https://docs.stripe.com/connect/using-v2-account-sessions.md).

When [creating an Account Session](https://docs.stripe.com/api/v2/core/account-sessions/create.md?api-version=2026-11-18.preview), enable network cost passthrough report by specifying `network_cost_passthrough_report` in the `components` parameter.

```curl
curl -X POST https://api.stripe.com/v2/core/account_sessions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account": "{{CONNECTED_ACCOUNT_ID}}",
    "components": {
        "network_cost_passthrough_report": {
            "enabled": true
        }
    }
  }'
```

After creating the account session and [initializing ConnectJS](https://docs.stripe.com/connect/get-started-connect-embedded-components.md#account-sessions), render the component in your front end.

## Render the component

#### JavaScript

```js
// Include this element in your HTML
const container = document.getElementById("container");
const networkCostPassthroughReport = stripeConnectInstance.create("network-cost-passthrough-report");
container.appendChild(networkCostPassthroughReport);
```

## Supported parameters

This embedded component has no additional parameters.

## Request access  (Private preview)

### Get access to the preview of the Network cost passthrough report Connect embedded component.

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/connect/supported-embedded-components/network-cost-passthrough-report" \
  -d '{"email": "EMAIL", "preview": "network_cost_passthrough_report_preview"}'
```
