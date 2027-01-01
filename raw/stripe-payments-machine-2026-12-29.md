<!-- Source URL: https://docs.stripe.com/payments/machine -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Machine payments

Allow agents to pay-per-call using MPP and x402.

Monetizing an API or service typically requires account creation, subscription selection, and payment entry. These flows require human input, which blocks agents from completing tasks autonomously.

Machine payments let agents pay for APIs and services programmatically. Your server returns a payment challenge, the agent presents a valid payment credential, and Stripe settles the payment to your Stripe balance.

Machine payments on Stripe works best with the Machine Payments Protocol (MPP) that is able to accept card and stablecoin payments. Stripe also supports stablecoin payments over the x402 protocol.

## Start accepting payments from agents

Learn how to accept machine payments from agents.
[Get started](https://docs.stripe.com/payments/machine/mpp.md)
## Features

Integrating with Stripe means reconciliation, reporting, and the rest of your Stripe workflows continue to work as expected.

|  |
| **Stripe payments** | Payments land directly in your Stripe balance and settle in fiat. Metrics, reporting, and multi-currency payouts work the same as any other payment in Stripe. |
| **Refunds** | Refunds are available through the [Refunds API](https://docs.stripe.com/refunds.md) and in the Dashboard. |
| **Microtransactions** | - For card payments through [Shared Payment Tokens (SPTs)](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md), the minimum amount is 0.50 USD. - For [stablecoin payments](https://docs.stripe.com/payments/stablecoin-payments.md), the minimum amount is 0.01 *OUSD* (A cryptocurrency pegged to a fiat currency or other asset to limit volatility. Stripe supports OUSD and USDC for stablecoin balances, although transfers on the Tempo network use USDC.e). - For [MPP sessions](https://docs.stripe.com/payments/machine/mpp/sessions.md), you can charge users for work in sub-cent increments, but the minimum settlement amount is 0.01 OUSD. |
| **Stripe Connect** | Machine payments are available for Connect platforms across all charge types. |

## Availability

Accept payments from agents with a variety of payment methods, including cards through [Shared Payment Tokens (SPTs)](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md) and [stablecoin payments](https://docs.stripe.com/payments/stablecoin-payments.md).

### Accept card payments

MPP supports fiat payments using cards with SPTs, which are scoped grants that let an agent use a customer’s payment method, such as a card, through your [Stripe profile](https://docs.stripe.com/get-started/account/profile.md). Each SPT includes usage and expiration limits.

SPTs are available to businesses in all US states. If your business operates outside the US, [view all supported countries](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md). You can accept SPTs in [all Stripe-supported currencies](https://docs.stripe.com/currencies.md), and issue them from the [Link Agent Wallet](https://link.com/agents).

### Accept stablecoin payments

Stripe supports stablecoin payments on both MPP and x402 protocols across the following networks and currencies.

| Protocol | Network | Currencies |
| --- | --- | --- |
| MPP | Tempo | OUSD, USDC.e |
| MPP | Solana | OUSD, USDC |
| x402 | Base | OUSD, USDC |

Stablecoin payments are available to businesses in all US states, except New York. For businesses operating outside of the US, email [machine-payments@stripe.com](mailto:machine-payments@stripe.com) with your Stripe account ID to request access to stablecoin payments in 30+ countries.

> #### Check OUSD availability
> 
> Before you build your integration, review Open Standard’s [geographic restrictions and prohibited use cases](https://joinopenstandard.com/legal/geo-restrictions-and-prohibited-use-cases) for restrictions on where and how you can use OUSD.

To enable the payment method:

1. Enable the **Stablecoins and Crypto** payment method for your account in the [Dashboard](https://dashboard.stripe.com/settings/payment_methods).
2. Stripe reviews your access request and contacts you for more details if necessary. After we approve your request, the Stablecoins and Crypto payment method becomes active in the Dashboard.

## Submit your integration

After you finish your integration, submit it for listing in the [Stripe Directory](https://docs.stripe.com/directory.md). The Directory is a catalog of tools and services that helps agents find your business.

Email [machine-payments@stripe.com](mailto:machine-payments@stripe.com) with:

- Your business name
- Your Stripe account ID
- Your Stripe profile ID. If necessary, [claim your Stripe profile](https://docs.stripe.com/get-started/account/profile.md).
- A link to your `llms.txt` file and links to any agent skills
- Whether your integration accepts SPTs, stablecoins, or both
- One to three example prompts that demonstrate your use case

## Integration guides

Learn how to add machine payments to any API or service using MPP or x402.

[Machine Payments Protocol (MPP)](https://docs.stripe.com/payments/machine/mpp.md): Use MPP to accept machine payments from agents.

[x402](https://docs.stripe.com/payments/machine/x402.md): Use x402 to accept machine payments from agents.

[Starter code](https://github.com/stripe-samples/machine-payments)
