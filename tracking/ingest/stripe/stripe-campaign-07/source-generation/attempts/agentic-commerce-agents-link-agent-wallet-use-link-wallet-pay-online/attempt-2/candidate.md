---
title: "Stripe — Enable Agents to Spend with Link Agent Wallet"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/use-link-wallet-pay-online"
raw_files:
  - "stripe-agentic-commerce-agents-link-agent-wallet-use-link-wallet-pay-online-2026-11-07.md"
tags: [stripe, link, agent-wallet, spend-requests, payments]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes a buyer’s agent creating a spend request, obtaining Link customer approval, and retrieving a credential to pay the seller. It requires `payment_methods.agentic` and lists US and Canadian customers for agent payments. Sellers can be elsewhere. The website guide provides no CLI package pin. See [[stripe-link-cli]] and [[source-github-link-cli]] for the separately versioned CLI baseline.

## Credential and approval flow

- Use a virtual card for an ordinary card form, a Shared Payment Token (SPT) for a supporting API or Stripe MPP challenge, or a Link Pay Token for a supported Stripe integration with Link enabled. The website’s CLI example selects `link_pay_token` as a credential type. Keep that example distinct from the versioned repository’s underlying request representation.
- Creation requires an amount and at least 100 characters of context shown to the customer. Virtual cards require merchant name and URL. Omit those with SPT and Link Pay Token, which use the network ID and merchant account ID respectively. Use an opaque idempotency key only for retries of the same logical purchase.
- Approval is requested by default and can be deferred. Present the approval URL and poll. The customer has 30 minutes from the approval request. The default poll timeout is 600 seconds, shorter than the approval window. Approval makes the credential available. `submitted`, `succeeded` and `failed` describe later payment states. See raw lines 50–158, 180–196 and 246–261.
- For hosted agents, the guide directs credential retrieval to a protected `0600` file. `--include card` without an output file exposes the full PAN, CVC and billing address to stdout, which can persist in transcripts and logs (raw lines 198–213).

## Next actions, recurring use and amount changes

Branch on the next action’s `resolution`. Only `auto_resume` continues polling the same request after the customer acts. The other documented resolutions require a new request, immediately or after completing the indicated action. Let the old request expire without canceling it or polling it. Inspect `payment_status_details` and `payment_history` for recorded failures (raw lines 263–317).

For supported customers, recurring virtual cards reset their spending limit each period. The seller schedules charges and the spend request stays approved across them. Check the seller’s result for each charge. Recurring cards still expire. Check the spend request’s `expires_at` and the card’s `valid_until` before reuse (raw line 178). Approving a higher total on a previously approved, unused card requires renewed approval. An unsuccessful increase leaves the original amount usable. Changing recurring terms requires a new request. Canceling a recurring request revokes its credential for future use without canceling the seller subscription (raw lines 160–178, 319–339 and 428–438).

## Detail locators

- Link Pay Token requires the token field and merchant account ID from the same checkout frame. If the required markers are absent, use an ordinary virtual card request for this checkout flow. The token is valid for up to 30 minutes or until the spend request expires. See raw lines 341–385 for the checkout steps.
- Raw lines 387–426 cover saved shipping addresses and optional outcome reports. Remove buyer personal data from report traces. Raw lines 440–451 show a test virtual-card request that does not charge the underlying payment method.

## Related

- [[stripe-agentic-commerce]] covers related commerce flows.
- [[stripe-shared-payment-tokens]] explains the payment credential model.

## Raw Sources

- [[raw/stripe-agentic-commerce-agents-link-agent-wallet-use-link-wallet-pay-online-2026-11-07|Stripe Link Agent Wallet spend guide, captured November 7, 2026]]
