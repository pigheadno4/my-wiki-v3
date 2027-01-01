<!-- Source URL: https://docs.stripe.com/agentic-commerce/protocols/ucp -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Universal Commerce Protocol

Universal Commerce Protocol (UCP) enables agentic commerce across platforms.

The [Universal Commerce Protocol](https://ucp.dev) (UCP) is an open standard that lets different participants in commerce transactions interoperate, with support for checkout, identity linking, order tracking, and secure payment token exchange (Stripe is a member of the UCP Tech Council). See [ucp.dev](https://ucp.dev) for the full specification.

UCP defines composable building blocks for commerce:

- **Checkout**: Create and manage checkout flows including cart management, tax calculation, and payment, with or without human intervention.
- **Identity linking**: OAuth 2.0 based authorization lets platforms act on a buyer’s behalf.
- **Order**: Monitor the status of shipping, delivery, and returns with webhook-based lifecycle updates.
- **Payment token exchange**: Platforms, businesses, and credential providers can securely exchange payment tokens and credentials.

## Stripe payment handlers for UCP

[UCP payment handlers](https://ucp.dev/latest/specification/payment-handler-guide/) define how payment instruments are acquired, exchanged, and processed between all participants in a transaction.

The [Stripe Payments handler](https://docs.stripe.com/agentic-commerce/protocols/ucp/stripe-payments-handler.md) lets platforms submit card and Apple Pay credentials for UCP checkouts processed by Stripe.

## Catalog feed

Platforms can find sellers through the Stripe directory and download each seller’s full catalog as a feed. See [Catalog Feed Discovery for UCP](https://docs.stripe.com/agentic-commerce/protocols/ucp/catalog-feed-discovery.md).

## See also

- [UCP specification and documentation](https://ucp.dev)
- [UCP GitHub repository](https://github.com/Universal-Commerce-Protocol/ucp)
- [UCP samples and reference implementations](https://github.com/Universal-Commerce-Protocol/samples)
