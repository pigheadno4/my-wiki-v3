<!-- Source URL: https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/balance-and-approval-policies -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Pay with a Link balance

Let your agent pay with money the customer holds in Link, and make purchases below an approval threshold the customer sets.

Link Agent Wallet lets AI agents securely make purchases online.

Users can add funds to their Link balance and set custom Approval Policies that control what an agent can buy on their behalf. For example, users can authorize small payments for tools and services the agent uses.

With balance and approval policies, agents can make purchases such as:

- Web search and image generation, billed per API call
- Purchases that wait for a condition, such as an item coming back in stock
- Purchases at a set time or on a schedule, such as a monthly reorder

Each approval policy belongs to one OAuth client, so a policy your customer sets for another agent doesn’t apply to yours. The customer’s [account spend limits](https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/use-link-wallet-pay-online.md#next-actions) still apply.

Use the Link SDK to integrate Link balance and approval policies into your agent. Then connect tools from Mercator that your agent can pay for and use.

## Before you begin

You need a registered OAuth client and the customer’s access token. Follow the steps in [Authorize your agent with Link Agent Wallet](https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/oauth.md).

> Link balance is available to customers in all US states, except New York.

## Understand the flow

How an agent pays from a customer's balance within their approval policy (See full diagram at https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/balance-and-approval-policies)

```text
[Agent] -- Retrieve the balance and approval policy --> [Link]
[Agent] -- Send a setup URL if the balance isn’t configured or too low --> [Customer]
[Customer] -- Add money and set an approval threshold --> [Link]
[Agent] -- Create a spend request with use_approval_policy --> [Link]
[Link] -- Link approves the request automatically --> [Agent]
[Agent] -- Pay with the credential --> [Seller]
```

To learn more, see the [Link balance docs](https://docs.link.com/guides/link-balance).

## Use a coding agent

In this example, you build an agent that can pay for tools and services online using the customer’s balance.

Use this prompt with your coding agent:

You can also follow the manual steps in the following sections.

## Initialize the SDK

Initialize the SDK with the customer’s access token. To refresh tokens automatically, pass `getAccessToken` instead of `accessToken`.

```ts
import Link, {LinkApiError} from '@stripe/link-sdk';

const link = new Link({accessToken: customerAccessToken});
```

## Check the balance and approval policy

Find the customer’s balance and retrieve their approval policy. Keep `balance.id` for spend requests. Amounts are in minor units.

```ts
const {eligible_for_balance} = await link.userInfo.retrieve();

// Find the balance payment method
const methods = await link.paymentMethods.list();
const balance = methods.find((method) => method.type === 'BALANCE');
const available = balance?.balance_details?.available_balance?.amount ?? 0;

// Retrieve the approval policy. A 404 means the customer hasn't set one for your agent.
const policy = await link.approvalPolicy.retrieve().catch((error) => {
  if (error instanceof LinkApiError && error.status === 404) return undefined;
  throw error;
});
const threshold = policy?.rules.find((rule) => rule.action === 'spend_request_create')
  ?.limits.per_purchase.amount;
```

Your agent can spend without approval when `available` covers the purchase and the amount up to `threshold`.

## Send the customer to set up their balance

If the customer has no balance, not enough money, or no approval policy configured for your agent, send them to Link to set up their balance and approval policy. Send the URL only when `eligible_for_balance` is `true`. If only the threshold is too low, the customer can approve the purchase manually, or you can send the setup URL with only the `desired_transaction_limit` parameter.

```ts
const setupUrl = new URL('https://app.link.com/balance/setup');
setupUrl.search = new URLSearchParams({
  key: publishableKey,
  client_id: clientId,
  desired_balance_amount: '1000',
  currency: 'usd',
  desired_transaction_limit: '500',
  completion_callback_url: 'https://yourapp.com/balance/callback',
}).toString();
```

- `desired_balance_amount` is the balance value you recommend, in minor units. Link prefills the amount to add.
- `desired_transaction_limit` is the auto approval threshold you recommend, in minor units.
- `completion_callback_url` is optional. It’s a callback URL registered with your OAuth client, where Link returns the customer after setup.

After the customer returns, rerun the balance and approval policy checks above to confirm they completed setup.

## Create a spend request

When spending money from the balance, create a spend request with the `use_approval_policy` flag. Link approves it automatically if it complies with the customer’s approval policy.

```ts
const spendRequest = await link.spendRequests.create({
  credential_type: 'shared_payment_token',
  payment_details: balance.id,
  network_id: networkId,
  amount, // In minor units
  currency: 'usd',
  use_approval_policy: true,
  idempotency_key: `${purchaseId}:policy`,
  context:
    'Paying Mercator for one image generation job that the customer asked the agent to run while they were away.',
});
```

If the spend request doesn’t comply with the customer’s approval policy, Link returns `retry_without_delegated_approval`. Retry the request without `use_approval_policy`, with `request_approval: true` and a new idempotency key, to ask the customer for approval.

See [Enable agents to spend](https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/use-link-wallet-pay-online.md) for more information on spend requests.

## Pay for tools with Mercator 

[Mercator](https://mercator.link/docs) gives agents access to paid services, such as web search and image generation, without separate accounts with each provider. Each tool call can cost as little as 0.01 USD, and agents often chain several tools to complete a task. Paying from the customer’s balance lets these calls go through without making them manually approve each one, up to their approval threshold.

Find a tool for your use case by searching Mercator.

```ts
const {endpoints} = await fetch(
  'https://mercator.link/v1/services/search?query=image%20generation',
).then((response) => response.json());
const {serviceId, method, path} = endpoints[0];
```

Get a quote for calling the tool:

```ts
const plan = {
  nodes: [{id: 'image', serviceId, method, path, input: {prompt: 'A happy dog in a park'}, dependsOn: []}],
};
const quote = await fetch('https://mercator.link/v1/quote', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({plan}),
}).then((response) => response.json());
```

Create a spend request and pay for the tool:

```ts
const decoded = await link.mpp.decode({
  url: 'https://mercator.link/v1/jobs',
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({plan, quote_token: quote.quoteToken, approved_total: quote.totalAmount, idempotency_key: purchaseId}),
});

const challenge = decoded.challenges[0];
const amount = Number(challenge.request_json.amount);
if (amount !== Math.round(Number(quote.totalAmount) * 100)) {
  throw new Error('Challenge amount differs from the quote');
}

// Create the spend request with challenge.network_id and amount, then pay
const result = await link.mpp.pay(decoded.request, {
  spendRequestId: spendRequest.id,
  approvedChallenge: decoded.www_authenticate,
});
const {jobId} = JSON.parse(result.body);
```

Poll Mercator until your job completes:

```ts
let response;
do {
  // Mercator holds the request up to 20 seconds, and returns 202 while the job runs
  response = await fetch(`https://mercator.link/v1/jobs/${jobId}`, {headers: {Prefer: 'wait=20'}});
} while (response.status === 202);
const job = await response.json(); // job.status is succeeded, partially_succeeded, or failed
```

If the payment outcome is uncertain, retry the same body and idempotency key with the same credential. Mercator returns the original job without charging again. Don’t create another spend request until you reconcile the first payment.

## See also

- [Authorize your agent with Link Agent Wallet](https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/oauth.md)
- [Enable agents to spend](https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/use-link-wallet-pay-online.md)
