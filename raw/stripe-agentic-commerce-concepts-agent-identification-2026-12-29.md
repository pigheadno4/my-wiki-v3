<!-- Source URL: https://docs.stripe.com/agentic-commerce/concepts/agent-identification -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Agentic payment detection

Understand the signals that identify AI agents and how your integration affects them.

Stripe identifies agent-initiated payments using three kinds of signals: the credential the agent uses to pay, the signals from the browser that the agent uses, and the identity that the agent presents on its requests. Agent-presented identity is the strongest of these signals because the agent proves who it is.

In *Radar* (Stripe Radar helps detect and block fraud by using machine learning. It's built into Stripe and requires no additional setup to get started), the `is_agent_initiated` [rule attribute](https://docs.stripe.com/radar/rules/supported-attributes.md#cards) is `true` when Stripe detects that an AI agent initiated a payment. Use that attribute to write [rules](https://docs.stripe.com/radar/rules.md) that allow, review, or block agent-initiated payments according to your policies.

## Signals by integration

The signals Stripe can use depend on your integration:

- **Accept agentic payment credentials**: Accept [shared payment tokens](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md) or use Stripe [agentic checkout](https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/checkout.md). The credential identifies the agent even when the agent doesn’t use a browser.
- **Use Stripe.js**: Accept payments with [Checkout](https://docs.stripe.com/payments/checkout.md#payment-uis), [Payment Links](https://docs.stripe.com/payment-links/create.md), or the [hosted invoice page](https://docs.stripe.com/invoicing/hosted-invoice-page.md). These integrations let Stripe collect browser signals.
- **Use Radar.js in your own checkout flow**: If your checkout flow doesn’t use Stripe.js, use Radar.js to collect [Radar Sessions](https://docs.stripe.com/radar/radar-session.md). Radar Sessions let Stripe collect browser signals without Stripe.js.

The following sections describe each kind of signal.

## Agentic payment credentials

In this case, the agent pays through a Stripe agentic product or with a credential that it was issued or given.

Examples of agentic payment credentials include:

- **Shared payment tokens**: The agent platform grants your business a [shared payment token (SPT)](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md), a scoped grant to use the customer’s payment method. The scope includes purchases made through Stripe [agentic checkout](https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/checkout.md) and the [Stripe Payments handler for UCP](https://docs.stripe.com/agentic-commerce/protocols/ucp/stripe-payments-handler.md).
- **Cards issued to agents**: The agent pays with a card issued specifically for agents, such as one-time-use cards from [Link Agent Wallet](https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet.md) or cards from [Stripe Issuing for agents](https://docs.stripe.com/issuing/agents.md). The agent uses the card like other [cards](https://docs.stripe.com/payments/cards.md).
- **Agentic network tokens**: The agent pays with a network token issued to the agent’s platform, such as Visa Intelligent Commerce or Mastercard Agent Pay.

## Browser signals

When Stripe.js or [Radar.js](https://docs.stripe.com/radar/radar-session.md) runs during checkout, Stripe observes the browser for signals that an agent is completing the payment. Stripe also observes these signals for agents using [WebMCP tools](https://docs.stripe.com/agentic-commerce/agents/webmcp.md) in Stripe payment UIs.

Browser signals apply only in the Stripe UIs where Stripe.js or Radar.js run:

- [Payment Links](https://docs.stripe.com/payment-links.md)
- [Checkout](https://docs.stripe.com/payments/checkout.md#payment-uis)
- [Elements](https://docs.stripe.com/payments/elements.md)
- [Radar Sessions](https://docs.stripe.com/radar/radar-session.md)
- [Hosted invoice page](https://docs.stripe.com/invoicing/hosted-invoice-page.md)

## Agent-presented identity

Some agents prove who they are by signing requests with a cryptographic signature from their operator, such as [Web Bot Auth](https://datatracker.ietf.org/doc/draft-ietf-webbotauth-httpsig-protocol/). Agents might also present a credential from an [agent identity protocol](https://docs.link.com/concepts/agent-identity) that describes the agent and who it acts for. The party that receives these requests can check this identity. Sometimes that party is Stripe.

## See also

- [Bot abuse prevention](https://docs.stripe.com/radar/bot-abuse.md)
- [Supported attributes for Radar rules](https://docs.stripe.com/radar/rules/supported-attributes.md)
- [Shared payment tokens](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md)
