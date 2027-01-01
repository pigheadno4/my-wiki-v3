<!-- Source URL: https://docs.stripe.com/agentic-commerce/sellers/one-time-payments -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Accept one-time payments from agents

Accept a single agent-initiated payment for a purchase.

If you already create and confirm `PaymentIntent`s, you can use the same integration to accept one-time agent-initiated payments using a [Shared Payment Token](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md) (SPT).

Use this guide if you:

- Use the Payment Intents API to create and confirm payments.
- Want to accept a single agent-initiated purchase programmatically (API or MCP).
- Receive an SPT (`spt_...`) from an agent for a specific purchase.

## Before you begin

- A [Stripe account](https://stripe.com/register) with a [Stripe profile](https://docs.stripe.com/get-started/account/profile.md). Agents use your profile ID (`profile_...`) to grant you SPTs. Find it in the [Dashboard](https://dashboard.stripe.com/profiles).
- An existing integration that creates and confirms `PaymentIntent`s.

## Expose a payment endpoint to agents

Agents need a way to send you an SPT when they complete a purchase. You can provide this interface through an API or MCP server. Both options use the same server-side logic to receive the SPT and create and confirm a `PaymentIntent`.

#### API

Add an endpoint that accepts the purchase information and SPT. The following endpoints are examples. Adapt their names, inputs, and responses for your product.

| Example endpoint | Purpose |
| --- | --- |
| `POST /purchases` | Create a purchase for a product or service and return a purchase ID and the amount due. |
| `POST /purchases/{id}/complete` | Accept the SPT, create and confirm the `PaymentIntent`, and return the result. |

The agent sends the SPT to the completion endpoint:

```json
POST api.example.com/purchases/purchase_123/complete
{
  "shared_payment_token": "{{SHARED_PAYMENT_TOKEN_ID}}"
}
```

Return a structured response that tells the agent whether the payment succeeded:

```json
{
  "purchase_id": "purchase_123",
  "status": "succeeded",
  "payment_intent": "pi_123"
}
```

#### MCP server

Provide the completion operation as a tool through your MCP server. Use clear tool names and descriptions to help agents determine when to call each tool. The following tools are examples. Adapt their names, inputs, and responses for your product.

| Example tool | Purpose |
| --- | --- |
| `create_purchase` | Create a purchase for a product or service and return a purchase ID and the amount due. |
| `complete_purchase` | Accept the SPT, create and confirm the `PaymentIntent`, and return the result. |

The following example registers a `complete_purchase` tool that accepts an SPT:

```typescript
server.registerTool(
  'complete_purchase',
  {
    description: 'Complete a purchase using a shared payment token.',
    inputSchema: {
      purchaseId: z.string(),
      sharedPaymentToken: z.string().startsWith('spt_'),
    },
  },
  async ({ purchaseId, sharedPaymentToken }) => {
    const result = await completePurchase({ purchaseId, sharedPaymentToken })
    return { content: [{ type: 'text', text: JSON.stringify(result) }] }
  },
)
```

## Accept the SPT with a PaymentIntent

In your completion endpoint or tool handler, pass the SPT in `payment_method_data[shared_payment_granted_token]`. Set `confirm` to `true` to confirm the `PaymentIntent` when you create it.

Send this request from your server with a [restricted API key](https://docs.stripe.com/keys/restricted-api-keys.md) that has the Payment Intents write permission. Store the key in an environment variable or secrets manager. Don’t embed it in your code. See [best practices for managing secret keys](https://docs.stripe.com/keys-best-practices.md).

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.preview" \
  -d amount=4500 \
  -d currency=usd \
  -d "payment_method_data[shared_payment_granted_token]={{SHARED_PAYMENT_TOKEN_ID}}" \
  -d confirm=true
```

When you confirm the `PaymentIntent`, Stripe creates a new `PaymentMethod` from the customer’s original payment method and assigns its ID to `payment_method`. Refunds, reporting, and subsequent events behave as if you provided the `PaymentMethod` directly.

## Handle the result

A `PaymentIntent` confirmed with an SPT succeeds or fails like any other payment. Return the result to the agent in your API response or MCP tool result.

If the payment requires additional customer authentication, the `PaymentIntent` has the `requires_action` status. Handle this status as you would for another payment method.

If your access to the SPT ends (for example, because the customer revokes it), Stripe sends a `shared_payment.granted_token.deactivated` webhook event. [Verify the webhook signature](https://docs.stripe.com/webhooks.md#verify-events) before you act on the event.

## Test your integration

In a sandbox, use the [test helper](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md#generate-an-spt-in-a-sandbox) to grant your account an SPT without an agent. Set `usage_limits` to simulate the limits an agent sets, such as the currency, a `max_amount` that matches your total, and an expiration.

```curl
curl https://api.stripe.com/v1/test_helpers/shared_payment/granted_tokens \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.preview" \
  -d payment_method=pm_card_visa \
  -d "usage_limits[currency]=usd" \
  -d "usage_limits[max_amount]=4500" \
  -d "usage_limits[expires_at]=1798761600"
```

Pass the returned token to your integration, then confirm that the `PaymentIntent` succeeds and that you receive the `shared_payment.granted_token.deactivated` webhook event. [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) to confirm that events come from Stripe.

To test in live mode, issue a one-time SPT from your own Link account with the `link-cli`. Use a small amount, because live mode charges the payment method you select. For steps, see [Test your live mode integration](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md#test-your-live-mode-integration).

## See also

- [Shared Payment Tokens](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md)
- [Agentic payment detection](https://docs.stripe.com/agentic-commerce/concepts/agent-identification.md)
- [Payment Intents API reference](https://docs.stripe.com/api/payment_intents.md)
