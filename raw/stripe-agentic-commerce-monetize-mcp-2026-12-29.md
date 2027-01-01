<!-- Source URL: https://docs.stripe.com/agentic-commerce/monetize-mcp -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Monetize your Model Context Protocol (MCP) server

Charge AI agents for one-time payments using MPP.

This guide shows how to charge AI agents for one-time purchases, such as service bookings, donations, or digital goods, by using a Model Context Protocol (MCP) server, Stripe, and the [Machine Payments Protocol (MPP)](https://docs.stripe.com/payments/machine/mpp.md).

The approach in this guide is experimental and works with AI agents that support MCP and can make HTTP requests that handle MPP. You can accept payments from agents with a variety of payment methods, including cards through [Shared Payment Tokens (SPTs)](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md) and [stablecoin payments](https://docs.stripe.com/payments/stablecoin-payments.md).

Payments settle through your existing Stripe or Connect setup, so you keep your receipts, fees, and customer relationship. The same link also falls back to your existing checkout or donation form for human users, so you don’t need to change how you currently accept payments to support agents.

> Nonprofits and fundraising platforms can use this flow to accept agent-initiated donations. The MPP receipt confirms the payment, but it doesn’t replace any donation acknowledgment or tax receipt that the nonprofit or platform must provide.

## Understand how payment works

When an AI agent calls one of your MCP tools, you can collect payment before you return a result.

When MPP defines the HTTP payment handshake:

1. The client requests a resource without payment.
2. Your server returns an HTTP `402` response with a payment challenge.
3. The client obtains an SPT credential and retries the request.
4. Your server verifies payment and returns the resource with a receipt.

In this pattern, your MCP tool validates the request, then returns a payment link. That link points to a separate HTTP endpoint that handles MPP. The agent posts to the URL, and MPP handles the challenge and credential flow at the HTTP layer.

The same URL can also work for human users. If a browser opens it, the endpoint recognizes the `Accept: text/html` header, redirects to a checkout page that you control, and prefills the relevant parameters. This example demonstrates browser detection and redirection, but it doesn’t implement a card checkout or donation form. Replace the placeholder route with your existing browser payment flow.

## Review the flow

The following sequence diagrams show how the same integration supports both the agent flow and browser fallback.

#### Agent flow

An agent calls an MCP tool, receives a payment link, and uses an SPT to pay for and complete the purchase. (See full diagram at https://docs.stripe.com/agentic-commerce/monetize-mcp)

```text
[Agent] -- Call the MCP tool --> [MCP tool]
[MCP tool] -- Validate the request --> [MCP tool]
[MCP tool] -- Return paymentLink --> [Agent]
[Agent] -- POST without a credential --> [Endpoint]
[Endpoint] -- Return a 402 payment challenge --> [Agent]
[Agent] -- Request an SPT --> [Agent wallet]
[Agent wallet] -- Return the SPT --> [Agent]
[Agent] -- Retry with the SPT --> [Endpoint]
[Endpoint] -- Verify payment and complete the purchase --> [Endpoint]
[Endpoint] -- Return confirmation and an MPP receipt --> [Agent]
```

#### Browser fallback

A customer opens the payment link in a browser and is redirected to a prefilled checkout page that the seller controls. (See full diagram at https://docs.stripe.com/agentic-commerce/monetize-mcp)

```text
[Customer] -- Open the payment link --> [Browser]
[Browser] -- Request with Accept: text/html --> [Endpoint]
[Endpoint] -- Redirect to a prefilled checkout page that you control --> [Browser]
```

## Before you begin

Make sure you have the following set up before you start:

- Access to [Shared Payment Tokens](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md) and a valid Stripe profile.
- A fulfillment flow that validates requests and completes purchases, such as checking availability, confirming inventory, or recording a donation.
- These environment variables:
  - `BASE_URL`: The base URL for your application
  - `STRIPE_SECRET_KEY`: Your Stripe secret key
  - `STRIPE_PROFILE_ID`: The [Stripe profile](https://dashboard.stripe.com/profiles) ID that the agent uses as the network ID when it issues the SPT

If you use [Connect](https://stripe.com/connect) to route funds to connected accounts, make sure you have the connected account ID available. Your charge type determines whether `STRIPE_PROFILE_ID` is your platform’s profile or the connected account’s profile. See [Choose the network ID for the charge type](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md?agent-seller=connect#choose-the-network-id-for-the-charge-type). If you use the connected account’s profile, see [Create a Stripe profile for a connected account](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md?agent-seller=connect#create-a-stripe-profile-for-a-connected-account).

## Use a coding agent

You can monetize an MCP server by giving your coding agent this prompt:

```bash
Read https://docs.stripe.com/agentic-commerce/monetize-mcp.md?lang=node, and update my MCP server to use MPP to charge for one-time purchases.
```

To build the integration yourself, follow the steps in this guide to define your MCP tool, create a server that handles MPP payments, and test the full payment flow.

You can also review the app’s [complete source code](https://github.com/stripe-samples/machine-payments/tree/main/mcp/server/node-typescript) on GitHub.

## Install dependencies

Install the required dependencies:

```bash
npm install @hono/node-server @modelcontextprotocol/sdk hono mppx stripe zod
```

## Define your catalog

This example shows a minimal catalog for testing. In production, replace it with your inventory and fulfillment logic.

```typescript
const catalog = [
  { id: 'coffee', title: 'Coffee', priceCents: 500 },
  { id: 'sticker', title: 'MCP sticker', priceCents: 200 },
]

type Purchase = {
  item: (typeof catalog)[number]
  quantity: number
  customerName: string
  customerEmail: string
}

export function getItem(itemId: string | null) {
  return catalog.find((item) => item.id === itemId)
}

export function validatePurchase(input: { item: (typeof catalog)[number] | undefined; quantity: number; customerName: string | null; customerEmail: string | null }): input is Purchase {
  return input.item !== undefined && Number.isInteger(input.quantity) && input.quantity >= 1 && input.customerName !== null && input.customerName.length > 0 && input.customerEmail !== null && input.customerEmail.length > 0
}

export function completeOrder(purchase: Purchase) {
  return { id: `${purchase.item.id}-${purchase.quantity}`, status: 'complete' }
}
```

## Define your MCP tool

The following example shows the MCP tool definition. It validates the purchase request and returns a payment link without handling payment directly.

```typescript
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js'
import {
  WebStandardStreamableHTTPServerTransport,
} from '@modelcontextprotocol/sdk/server/webStandardStreamableHttp.js'
import { z } from 'zod'
import { getItem, validatePurchase } from './catalog.js'

function createMcpServer(): McpServer {
  const server = new McpServer({
    name: 'your-mcp-server',
    version: '1.0.0',
  })

  server.registerTool(
    'create_purchase_link',
    {
      description:
        'Returns a payment link for a one-time purchase. ' +
        'POST to the link with an MPP credential to pay automatically, ' +
        'or open it in a browser to preview the browser checkout fallback.',
      inputSchema: {
        itemId: z.string(),
        quantity: z.number().int().positive(),
        customerName: z.string(),
        customerEmail: z.string(),
      },
    },
    async ({ itemId, quantity, customerName, customerEmail }) => {
      const params = new URLSearchParams({
        itemId,
        quantity: String(quantity),
        customerName,
        customerEmail,
      })
      const paymentLink = `${process.env.BASE_URL}/api/purchase?${params}`

      // Do your normal business logic
      const item = getItem(itemId)
      if (!item) throw new Error('Item not found')
      if (!validatePurchase({ item, quantity, customerName, customerEmail })) {
        throw new Error('Invalid purchase request')
      }

      return {
        content: [{
          type: 'text',
          text: JSON.stringify({
            // This link must be MPP enabled
            paymentLink,
            instructions: {
              agent: `POST to paymentLink. Server returns 402 on first call — use link-cli to obtain an SPT for networkId "${process.env.STRIPE_PROFILE_ID}" and retry.`,
              browser: 'Open paymentLink in a browser to view the placeholder checkout page.',
            },
            item: {
              title: item.title,
              quantity,
              price: `${(item.priceCents / 100).toFixed(2)} USD`,
            },
          }, null, 2),
        }],
      }
    },
  )

  return server
}

export async function handleMcpRequest(request: Request): Promise<Response> {
  const server = createMcpServer()
  const transport = new WebStandardStreamableHTTPServerTransport({
    sessionIdGenerator: undefined,
    enableJsonResponse: true,
  })

  await server.connect(transport)
  try {
    return await transport.handleRequest(request)
  } finally {
    await server.close()
  }
}
```

## Create your server

The following example shows the HTTP endpoint that handles MPP payments for agents and redirects browsers to a checkout flow that you control. It also hosts the MCP tool.

```typescript
import crypto from 'crypto'
import StripeClient from 'stripe'
import { serve } from '@hono/node-server'
import { Hono } from 'hono'
import { Mppx, stripe } from 'mppx/server'
import { completeOrder, getItem, validatePurchase } from './catalog.js'
import { handleMcpRequest } from './mcp.js'

if (!process.env.STRIPE_SECRET_KEY) {
  throw new Error('STRIPE_SECRET_KEY environment variable is required')
}
if (!process.env.STRIPE_PROFILE_ID) {
  throw new Error('STRIPE_PROFILE_ID environment variable is required')
}
if (!process.env.BASE_URL) {
  throw new Error('BASE_URL environment variable is required')
}

// Secret used to secure payment challenges
// https://mpp.dev/protocol/challenges#challenge-binding
const mppSecretKey = crypto
  .createHmac('sha256', process.env.STRIPE_SECRET_KEY)
  .update('mpp-challenge-signing')
  .digest('base64')

const stripeClient = new StripeClient(process.env.STRIPE_SECRET_KEY)

const stripeMachinePayments = stripe.create({
  client: stripeClient,
  networkId: process.env.STRIPE_PROFILE_ID,
  livemode: !process.env.STRIPE_SECRET_KEY.includes('_test_'),
  // connect: connectOptions,
})

const mppx = Mppx.create({
  methods: [stripeMachinePayments.spt.charge()],
  secretKey: mppSecretKey,
})

// GET or POST /api/purchase?itemId=...&quantity=...
async function handler(request: Request): Promise<Response> {
  const url = new URL(request.url)
  const params = url.searchParams

  // Browser redirect — replace the placeholder route with your checkout flow
  const accept = request.headers.get('Accept') ?? ''
  if (accept.includes('text/html')) {
    return Response.redirect(new URL(
      `/checkout/${params.get('itemId')}?${params}`,
      process.env.BASE_URL,
    ))
  }

  // Agent/programmatic path — MPP 402-challenge flow
  const item = getItem(params.get('itemId'))
  if (!item) return Response.json({ error: 'Not found' }, { status: 404 })
  const quantity = Number(params.get('quantity'))
  const customerName = params.get('customerName')
  const customerEmail = params.get('customerEmail')
  const purchase = { item, quantity, customerName, customerEmail }
  if (!validatePurchase(purchase)) {
    return Response.json({ error: 'Invalid purchase request' }, { status: 400 })
  }

  const result = await mppx.compose([
    'stripe/charge',
    {
      amount: ((purchase.item.priceCents * purchase.quantity) / 100).toFixed(2),
      currency: 'usd',
      decimals: 2,
      description: purchase.item.title,
    },
  ])(request)

  if (result.status === 402) return result.challenge

  // Payment confirmed — run your business logic
  const order = completeOrder(purchase)
  return result.withReceipt(Response.json({ success: true, orderId: order.id }))
}

const app = new Hono()

app.post('/mcp', (context) => handleMcpRequest(context.req.raw))

app.on(['GET', 'POST'], '/api/purchase', (context) =>
  handler(context.req.raw),
)

app.get('/checkout/:itemId', (context) => {
  return context.text(
    'Replace this route with the browser checkout flow for your application.',
  )
})

serve({
  fetch: app.fetch,
  port: Number(process.env.PORT ?? 4242),
})
```

This example uses a basic implementation of an MCP endpoint. For a production deployment, make sure to add authentication and other controls that your application requires.

### Configure Connect 

If you’re using Connect, define `connectOptions` before the `stripe.create()` call and uncomment the `connect` line:

```typescript
const connectedAccountId = process.env.STRIPE_CONNECTED_ACCOUNT_ID

const connectOptions = {
  applicationFeeAmount: 250,

  // Direct charge — the PaymentIntent is created directly on the connected
  // account. Pass the connected account ID as `stripeAccount` instead of
  // `transferData`/`onBehalfOf`.
  stripeAccount: connectedAccountId,

  // Destination charge — the PaymentIntent is created on your platform
  // account and funds move to the connected account after the charge.
  // `onBehalfOf` is optional; set it if you want the connected account's
  // statement descriptor, MCC, and so on to apply to the charge.
  // transferData: { destination: connectedAccountId },
  // onBehalfOf: connectedAccountId,
}
```

## Test your integration

You can test the full agent payment flow end to end by connecting your MCP server and the Link agent wallet to an agent harness that you control, such as [Claude Code](https://docs.claude.com/en/docs/claude-code), then asking the agent to complete a payment. When everything is configured correctly, the agent can use your MCP server and the Link agent wallet independently to discover your tool, call the payment endpoint, obtain a credential, and complete the purchase.

### Start your server

Start the server to host both the MCP tool and payment functionality:

```bash
npx tsx --env-file=/absolute/path/to/.env /absolute/path/to/server.ts
```

### Add your MCP server

Add your MCP server to an agent harness that you control. Replace `https://example.com/mcp` with the URL where your server is running. For local testing, this URL is `http://localhost:4242/mcp` by default.

#### Claude Code

Run the following command:

```bash
claude mcp add --transport http paid-catalog https://example.com/mcp
```

#### Codex

Run the following command:

```bash
codex mcp add paid-catalog --url https://example.com/mcp
```

#### Other

Add this HTTP server configuration to your MCP client:

```json
{
  "mcpServers": {
    "paid-catalog": {
      "type": "http",
      "url": "https://example.com/mcp"
    }
  }
}
```

Consult your client’s documentation for the configuration file location.

### Add the Link agent wallet skill

Add the [Link agent wallet skill](https://github.com/stripe/link-cli) so the agent can provision a shared payment token to pay:

```bash
npx skills add stripe/link-cli
```

### Configure test mode

Add an instruction to your agent’s context, such as in `CLAUDE.md` or the system prompt, that identifies the flow as a test. This signals the Link agent wallet to create shared payment tokens in a [sandbox](https://docs.stripe.com/sandboxes.md), which return test credentials and don’t charge the underlying payment method.

With that configuration in place, make sure that your agent passes the `--test` flag when it creates a spend request so the entire flow runs against test credentials end to end.

### Ask the agent to complete a payment

Prompt the agent to use your MCP server to make a purchase.

```bash
Use the `create_purchase_link` tool from the paid-catalog MCP to purchase one item with the ID `coffee` for a customer named `Alice` with the email `test@example.com`.

This flow uses test mode, so it doesn't move real funds. Make sure you use the test mode flag when you create the Link spend request.
```

When you configure your integration correctly, the agent calls your MCP tool, receives the payment link, follows the returned Link CLI instructions to obtain a sandbox credential, and completes the payment.

### Verify expected behavior

Verify these behaviors during testing:

- The order is completed in your system.
- The payment succeeds.
- The link shows a checkout page when you open it in a browser.
- If you use [Connect](https://docs.stripe.com/connect.md), your integration routes funds to the expected connected account.

You can also test the payment endpoint directly, open it in a browser, or use the [Link CLI](https://github.com/stripe/link-cli) to make an MPP payment request manually.

## List your MCP server on the Stripe Directory

After you finish your integration, submit it for listing in the [Stripe Directory](https://docs.stripe.com/directory.md), a catalog of tools and services that helps agents find your business.

Email [machine-payments@stripe.com](mailto:machine-payments@stripe.com) with:

- Your business name
- Your Stripe account ID
- Your Stripe profile ID. If necessary, [claim your Stripe profile](https://docs.stripe.com/get-started/account/profile.md).
- A link to your `llms.txt` file and links to any agent skills
- One to three example prompts that demonstrate your use case

## See also

- [Link agent wallet](https://github.com/stripe/link-cli)
- [Machine Payments Protocol (MPP)](https://docs.stripe.com/payments/machine/mpp.md)
- [Shared Payment Tokens (SPT)](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md)
