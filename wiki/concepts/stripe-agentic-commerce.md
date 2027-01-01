---
title: "Stripe Agentic Commerce Suite"
type: concept
category: technology
tags: [stripe, agentic-commerce, ai-agents, product-catalog, v2-api, catalog-feed]
---

## Overview

Stripe's **Agentic Commerce Suite (ACS)** lets sellers make products discoverable and accept payments across AI chat agents with a single integration. Uses v2 API namespace.

The November 7, 2026 [Stripe-managed retail checkout guide](https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/checkout) documents availability in the US, Canada, and select European countries. The same guide marks handling every checkout event through seller-hosted hooks as US private preview. See [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout]] for the workflow and scope.

> [!warning] Contradiction in availability scope
> Earlier ACS summaries used an undifferentiated US-only label. The November 7, 2026 retail guides give different availability for Stripe-managed checkout and the US private preview for sellers handling the full checkout lifecycle. See [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout]] and [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout-hooks]].

## How It Works

1. **Catalog feed**: upload product data (CSV/TSV) via v2 `ProductCatalogImport` API → Stripe indexes products for AI agents
2. **AI agent discovers products**: agents query Stripe's indexed catalog
3. **Agent-initiated checkout**: Stripe handles the checkout flow; seller listens to `checkout.session.completed`

The November 7, 2026 retail guide describes four independently usable stages: catalog, checkout, payments, and orders. Its examples include a Stripe catalog with checkout and payments outside Stripe, and a seller-run UCP checkout with the Stripe Payments handler. See [[source-stripe-agentic-commerce-sellers-use-cases-retail-how-it-works]] for the default roles and seller options.

A seller running its own UCP checkout can advertise the Stripe Payments handler and accept a card SPT on checkout completion. The seller confirms a Stripe PaymentIntent with that token. See the November 7, 2026 [[source-stripe-agentic-commerce-sellers-use-cases-retail-ucp|seller-run UCP checkout guide]] for prerequisites and the seller-side contract.

- [[source-stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents#November 2026 agentic selling for Connect SaaS platforms]] — Agentic selling access, product feed and optional order hooks for Connect SaaS platforms.

## Catalog Feed API (v2)

```js
stripe.v2.commerce.productCatalog.imports.create({ feed_type, mode: 'upsert' })
```

**Feed types**:

- `product` — full catalog (recommend daily)
- `inventory` — incremental stock updates
- `pricing` — incremental price updates

**Import flow**: create → presigned URL → `PUT` CSV (max 4 GB) → poll until terminal state (`succeeded`/`succeeded_with_errors`/`failed`)

**v2 webhooks**: `v2.commerce.product_catalog.imports.succeeded/succeeded_with_errors/failed` — retrieve full object via `related_object.url`

## Order Fulfillment

Listen to `checkout.session.completed`. Expand with `Stripe-Version: 2025-12-15.preview` to get all line items, taxes, and payment details in one call. SKU at `LineItems.Data[].price.external_reference`.

## Optional Hooks

**Order approval hook**: Stripe calls your endpoint before confirming payment; 4-second timeout; must be idempotent (424 on error, agents may retry); returns `approved`/`declined`.

**Checkout customization hook**: dynamic tax rates + shipping options returned to Stripe before checkout; same idempotency requirement.

The November 7, 2026 retail guide marks order approval, checkout customization, and the product price and availability hook as Frontier. Handling every checkout event through seller-hosted endpoints is a separate US-only private preview. See [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout-hooks]] for the request and response contracts and their payment boundaries.

- [[source-stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents#Checkout hooks, tax and fees]] — Connect SaaS checkout hooks, separate timeout behavior and exact response scopes.

## Manual Capture

Set in Dashboard; capture via `POST /v1/payment_intents/:id/capture` with `Stripe-Version: 2025-09-30.preview`.

Stripe's November 7, 2026 managed retail orders guide describes immediate capture by default, a Dashboard setting for manual capture, and capture through the PaymentIntent endpoint. It also routes successful-checkout cancellations to the seller's refund flow. See [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout-orders]] for order operations.

## Custom Integration (Third-Party Processors)

For merchants using third-party processors, ACS uses a **reverse API** pattern — Stripe calls YOUR backend.

The November 7, 2026 guide scopes the full seller-hosted checkout lifecycle to US private preview. The four hooks below describe the earlier custom integration guide. See [[source-stripe-agentic-commerce-custom-integration]] and [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout-hooks]].

1. `POST /agentic/checkouts` — create checkout, return line items + fulfillment options + totals
2. `POST /agentic/checkouts/:id` — update checkout (shipping selection, address change); set `ready_for_payment`
3. `POST /agentic/checkouts/:id/confirm` — receive SPT + risk details; resolve SPT → charge via your processor → record payment
4. `GET /agentic/checkouts/:id` — return current checkout state

**Shared Payment Token (SPT)**: resolve via `POST /v1/shared_payment/granted_tokens/:id/resolve` → `agentic_token` or `dpan` credentials (number, exp, cryptogram, ECI). Stripe may use Mastercard Agent Pay or Visa Intelligent Commerce tokens.

**Record payment**: `POST /v1/payment_records/report_payment` with SPT ID, amount, outcome (`guaranteed`), `processor_details[type]=custom`.

**Checkout status enum**: `incomplete` | `ready_for_payment` | `requires_escalation` | `processing` | `completed` | `canceled`

## Agent-Side Integration (For AI Interfaces)

ACS also enables AI interfaces (agents) to embed commerce. Two modes:

- **Embedded** (full): Delegated Checkout API manages full checkout; Stripe handles routing, auth, retries, SPT creation
- **Redirect** (feed-only): ingest seller product catalogs via SFTP, handle checkout independently

**OCA (Orchestrated Commerce Agreement)**: required bilateral connection; only seller initiates; agent confirms via `POST /v2/orchestrated_commerce/agreements/:id/confirm`; v2 webhooks: `created`, `partially_confirmed`, `confirmed`, `terminated`

**SFTP product feed**: Stripe delivers seller catalogs to agent's SFTP server; `disable_checkout: true` = discovery only; SSH keys rotated every 365 days

**RequestedSession lifecycle**: Create → update fulfillment address → select shipping → collect PaymentMethod → confirm (with RadarSession or raw risk signals)

**424 retry**: Stripe returns 424 if seller API fails — retry transient errors

**Next actions**: `shared_payment.issued_token.requires_action` for Klarna/Affirm/3DS — provide `return_url` at confirm

**MPF warning**: agents with end-to-end checkout may have marketplace facilitator tax obligations

- [[source-stripe-agentic-commerce-agents-webmcp]] — November 2026 experimental browser WebMCP guide for Stripe payment UIs, runtime discovery and user confirmation.

- [[source-stripe-agentic-commerce-for-agents#April 2026 preview Orchestrated Commerce Agreements API|April 2026 preview Orchestrated Commerce Agreements API]] — The April 22, 2026 preview documents automatic agreement confirmation on behalf of the agent at first SPT issuance to the seller, and on behalf of the seller when the SPT payment is processed.

## MCP App Monetization

Stripe also supports adding checkout to **MCP apps** (Model Context Protocol hosts like ChatGPT and Claude) for one-time purchases, subscriptions, tips, and donations.

Two modes:

- **Redirect** (public): prebuilt Checkout page in new tab; 40+ payment methods, subscriptions, 3DS, promo codes, tax — all integrated
- **Instant Checkout** (OpenAI private beta): stays in chat; cards/Apple Pay/Google Pay/Link only; no subscriptions/3DS/saved payment methods natively

See [[source-stripe-mcp-monetize]] for the full feature comparison.

**Redirect integration**: register `buy-products` MCP tool → `stripe.checkout.sessions.create()` → return URL; client calls `app.openLink()`. Fulfillment via `checkout.session.completed` webhook.

**Instant Checkout integration**: requires Stripe profile + Network ID; client calls `window.openai.requestCheckout()` with SPT payment provider; `complete_checkout` MCP tool receives SPT → `stripe.paymentIntents.create({ shared_payment_granted_token: spt, confirm: true })`. Use `payment_mode: "test"` for sandbox.

- [[source-stripe-agentic-commerce-monetize-mcp]] — November 2026 experimental MCP server guide for one-time MPP payments on a separate HTTP endpoint and merchant browser fallback.

## Agent discovery versus payment

In [Stripe AI at `335fe82`](../sources/stripe/github/source-github-ai.md), Directory Inspect looks up a known business hostname without credentials. A missing entry does not rule out support. A listed action is not permission to send money. The separate `stripe pay` workflow uses `--format json --dry-run` for review without a transfer or an approval request. A pending approval or a returned link with `transfer_sent: false` is not a completed payment. These are [[stripe-agent-skills]] instructions, not requirements for the Agentic Commerce Suite checkout API.

## Relationship to Other Products

- [[agentic-commerce]] — industry-wide agentic commerce concept (PayPal Store Sync/Agent Ready, ACP protocol)
- [[stripe-off-session-payments]] — off-session payments API (related: recurring payments infrastructure)

## Sources

- [[source-stripe-mcp]] — Related guide from November 7, 2026 on Stripe’s own MCP server for agent access to Stripe APIs and knowledge searches, including authentication and Dashboard approval.


- [[source-stripe-agentic-commerce-for-sellers]] — seller integration guide: catalog feed upload, order fulfillment, hooks, manual capture
- [[source-stripe-agentic-commerce-custom-integration]] — custom integration (third-party processors): reverse API hooks, SPT resolve, payment recording
- [[source-stripe-mcp-monetize]] — MCP app monetization: Redirect vs Instant Checkout (OpenAI private beta) comparison
- [[source-stripe-mcp-accept-payment]] — MCP accept payment: full Redirect + Instant Checkout integration code, SPT + PaymentIntent, testing checklist
- [[source-stripe-agentic-commerce-for-agents]] — Agent integration: OCA lifecycle, SFTP feed, RequestedSession, payment methods, next actions, mobile, MPF warning

- [[source-stripe-agentic-commerce-agents-link-agent-wallet]] — November 2026 product guide for Link Agent Wallet payments, financial insights and Link API authorization.

- [[source-stripe-agentic-commerce-sellers-use-cases-booking]] — November 2026 seller guide for agent booking interfaces, payment handlers and safe completion retries.

- [[source-stripe-agentic-commerce-sellers-use-cases-retail-catalog]] — November 2026 seller guide for catalog export, price and availability checks, and promotions.

## December 2026 documentation

- [[source-stripe-agentic-commerce-agents-elements#December 29, 2026 · Collect cards for agentic tokens with Elements|Collect cards for agentic tokens with Elements]] — December 29, 2026 Stripe agent platform guide to saving Visa and Mastercard cards without charging through Elements and the Intents APIs, then validating them on the server for agentic token enrollment.
- [[source-stripe-agentic-commerce-agents-embed-checkout#December 29, 2026 · Embed checkout UIs within your agent|Embed checkout UIs within your agent]] — December 29, 2026 Stripe guide to choosing an embedded form or Elements for AI assistants to collect new details or let buyers confirm saved information within requested scopes.
- [[source-stripe-agentic-commerce-agents-link-agent-wallet-balance-and-approval-policies#December 29, 2026 · Pay with a Link balance|Pay with a Link balance]] — December 29, 2026 Link Agent Wallet guide to automatic approval when the customer’s balance covers the purchase and the amount is within that OAuth client’s policy threshold, manual approval fallback and Mercator payment recovery.
- [[source-stripe-agentic-commerce-concepts-agent-identification#December 29, 2026 · Agentic payment detection|Agentic payment detection]] — December 29, 2026 Stripe guide to Radar rules for agent-initiated payments, browser signal requirements and credential-based detection without a browser.
- [[source-stripe-agentic-commerce-concepts-agentic-tokens#December 29, 2026 · Agentic tokens|Agentic tokens]] — December 2026 private-preview guide for agent platforms enrolling Visa or Mastercard cards and resolving active issued SPTs for amount-specific, single-use cryptograms.
- [[source-stripe-agentic-commerce-sellers-one-time-payments#December 29, 2026 · Accept one-time payments from agents|Accept one-time payments from agents]] — December 29, 2026 Stripe seller guide to accepting a single agent purchase through an API or MCP server with a purchase-specific SPT and an existing Payment Intents integration, illustrated with `2026-09-30.preview`.
- [[source-stripe-directory-inspect#December 29, 2026 · Inspect transaction routes for a business|Inspect transaction routes for a business]] — Stripe Directory Inspect preview guide (`2026-10-28.preview`) for agents checking transaction routes for a known business hostname and falling back when no usable route is listed.

- [[source-stripe-agentic-commerce-agents-link-agent-wallet#December 29, 2026 · Link Agent Wallet|Link Agent Wallet]] — December 29, 2026 Link Agent Wallet guide to when an agent can spend a customer’s Link balance without approval and when a spend request needs approval.
- [[source-stripe-agentic-commerce-sellers-use-cases-booking#December 29, 2026 · Accept service bookings and payments from agents|Accept service bookings and payments from agents]] — December 29, 2026 Stripe seller guide to accepting agent bookings through web checkout, APIs or MCP and processing customer-approved payment credentials.

- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout#December 29, 2026 · Stripe-managed checkout for agent purchases|Stripe-managed checkout for agent purchases]] — December 2026 seller guide to Stripe-managed retail checkout for agent purchases, catalog imports, agent approval and order fulfillment
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-ucp#December 29, 2026 · Use your own checkout|Use your own checkout]] — Stripe seller guide to configuring the payments handler and charging card SPTs in a seller-run UCP checkout.
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-how-it-works#December 29, 2026 · How selling through agents works|How selling through agents works]] — Retail guide to Stripe-managed agent purchases and seller control over catalog, checkout, payments and orders.

- [[source-stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents#December 29, 2026 · Sell through agents as a SaaS platform|Sell through agents as a SaaS platform]] — Stripe Connect SaaS guide to US agent selling, connected-account catalog imports and checkout approval hooks
- [[source-stripe-mcp#December 29, 2026 · Model Context Protocol (MCP)|Model Context Protocol (MCP)]] — December 29, 2026 guide to Stripe’s MCP server for AI agents, OAuth session expiry, API key migration and connected-account access.
