---
title: "Stripe Shared Payment Tokens (SPT)"
type: concept
category: technology
tags: [stripe, spt, shared-payment-token, agentic-commerce, agent, seller, machine-payments]
---

## Overview

A **Shared Payment Token (SPT)** is a scoped, time-limited grant of a customer's payment method from an agent to a seller. The agent controls the scope (max amount, expiration, currency); the seller uses the SPT to create a PaymentIntent without ever seeing the raw payment method. The full May 12, 2026 Stripe guide described availability to agents, customers, and sellers in the US; the November 7 variant index does not establish current geography or account eligibility.

Two API objects:
- `shared_payment.issued_token` — the agent's view (they issue it)
- `shared_payment.granted_token` — the seller's view (they receive it)

## Seller Flow

```js
// Before creating or confirming with referral fee terms, retrieve the granted token and compare referral_fee_details.rate.percentage with the agreement. If it differs, stop and ask the issuer for a corrected token.
stripe.paymentIntents.create({
  payment_method_data: { shared_payment_granted_token: 'spt_xxx' },
  confirm: true
})
// Stripe clones the payment method. Buyer refunds do not reverse referral fees.
```

In the [[source-stripe-agentic-commerce-concepts-shared-payment-tokens-referral-fees#December 29, 2026 · Collect referral fees with shared payment tokens|referral fee private preview]], a buyer refund or dispute leaves the fee in place. Reversals are unavailable. The issuer and fee payer arrange any agreed reimbursement directly. Sellers and Connect platforms can match Fees API entries of type `referral_fee` to the charge using `incurred_by.id`. The token issuer checks the monthly invoice on the issuing account.

Test with: `stripe.testHelpers.sharedPayment.grantedTokens.create({ payment_method, usage_limits })`

Seller webhook: `shared_payment.granted_token.deactivated`

- [[source-stripe-agentic-commerce-sellers-use-cases-booking]] — November 2026 seller guide for agent booking interfaces, payment handlers and safe completion retries.

## Agent Flow

```js
// 1. Collect PM via Payment Element (sellerDetails filters compatible methods)
stripe.preparePaymentMethod({ elements })

// 2. Issue SPT to seller
stripe.sharedPayment.issuedTokens.create({
  payment_method: 'pm_xxx',
  seller_details: { network_business_profile: 'profile_xxx' },
  usage_limits: { currency: 'usd', max_amount: 1000, expires_at: timestamp },
  return_url: 'https://...'
})

// 3. Handle next actions (3DS, redirects)
stripe.handleNextAction({ hashedValue: next_action.use_stripe_sdk.value })

// 4. Revoke if needed
stripe.sharedPayment.issuedTokens.revoke('spt_xxx')
```

At the retained `@stripe/link-cli@0.13.0` baseline, a consumer-side agent can also obtain an SPT from a Link wallet for a Stripe MPP `402` challenge. `link-cli mpp pay` extracts the challenge's network ID and amount, creates a user-approved spend request, retrieves the SPT, and retries with the payment credential. The SPT is one-time use; a failed payment requires a new spend request.

- [[source-stripe-api-shared-payment-issued-token-object]] — November 2026 Issued Token object, including customer next actions and deactivation reasons.

- [[source-stripe-shared-payment-tokens#April 2026 preview Shared Payment Issued Token|April 2026 preview Shared Payment Issued Token]] — The April 22, 2026 preview documents issuer-side Create, Retrieve, and Revoke, as well as seller profile context.

- [[source-stripe-agentic-commerce-for-agents#April 2026 Stripe Network Business Profiles API preview]] — 2026-04-22.preview reference. Dated Stripe Network Business Profiles requests and verification scope.

- [[source-stripe-issuing-agents]] — November 2026 Issuing for agents guide for the separate Issuing card-backed seller token route, alongside direct browser card use.
- [[source-stripe-issuing-cards-create-payment-method]] — November 2026 guide for creating an Issuing-backed PaymentMethod before separate seller-token issuance.

## Supported Payment Methods

The May 12, 2026 seller-and-agent guide lists cards, Link, Apple Pay, Google Pay, Klarna, and limited Affirm. Stripe says it might use Mastercard Agent Pay or Visa Intelligent Commerce network tokens on an agent's behalf. For Affirm, the buyer must navigate and confirm the loan-application UI; the agent might not interact with it programmatically or render it on a browser outside its navigation control, and agent marketing must follow Affirm's payment-option-specific compliance guidance. The November 7 variant index does not establish current method eligibility.

## Agent Webhooks

| Event | Meaning |
| --- | --- |
| `requires_action` | Customer must complete 3DS/redirect |
| `active` | Required action completed |
| `used` | Seller used the SPT; check the PaymentIntent separately for the payment outcome |
| `deactivated` | Revoked or expired |

## Usage Limits

Agent sets `max_amount`, `currency`, `expires_at`. Usage limits enforce the transaction scope — seller can't exceed them.

## Sources

- [[source-stripe-shared-payment-tokens]] — May 12, 2026 full seller and agent SPT guide with public-preview examples; November 7 base URL is a Sellers/Agents/Connect variant index only
- [[source-github-link-cli]] — package-qualified Link CLI implementation of approval-gated SPT issuance and MPP payment

- [[source-stripe-api-shared-payment-granted-token-object]] — November 2026 seller-side object reference for usage and deactivation reasons.
- [[source-stripe-shared-payment-tokens#November 2026 Shared Payment Issued Token Create API]] — Issuer Create API for a payment method, seller and usage limits.

## December 2026 documentation

- [[source-stripe-api-shared-payment-issued-token#December 29, 2026 · Shared Payment Issued Tokens|Shared Payment Issued Tokens]] — December 29, 2026 Stripe Issued Token API overview covering issuer operations and seller payment processing on Stripe or through credential forwarding off-Stripe.
- [[source-stripe-shared-payment-tokens#December 29, 2026 · Create a SharedPaymentIssuedToken|Create a SharedPaymentIssuedToken]] — December 29, 2026 Stripe Issued Token Create REST reference covering required usage limits, optional payment method and conditional seller details.

- [[source-stripe-agentic-commerce-concepts-shared-payment-tokens-referral-fees#December 29, 2026 · Collect referral fees with shared payment tokens|Collect referral fees with shared payment tokens]] — December 29, 2026 private preview guide for agent and marketplace SPT referral fees, seller or Connect platform rate checks, Stripe-only processing even at 0%, and separate monthly invoicing.

- [[source-stripe-agentic-commerce-protocols-ucp-stripe-payments-handler#December 29, 2026 · Stripe Payments handler for UCP|Stripe Payments handler for UCP]] — Stripe UCP Payments handler guide for card and card-funded Link SPTs, direct wallet credentials and checkout completion.
