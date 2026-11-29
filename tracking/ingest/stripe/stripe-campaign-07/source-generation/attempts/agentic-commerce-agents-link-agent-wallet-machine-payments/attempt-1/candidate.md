---
title: "Stripe — Pay Machine-Payment Businesses with Link Agent Wallet"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/machine-payments"
raw_files:
  - "stripe-agentic-commerce-agents-link-agent-wallet-machine-payments-2026-11-07.md"
tags: [stripe, link, agent-wallet, machine-payments, shared-payment-token]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes the buyer-side Link Agent Wallet flow for [[stripe-machine-payments|Machine Payments]] using a one-time Shared Payment Token (SPT). The agent needs `payment_methods.agentic` authorization. For a paid endpoint’s HTTP 402 challenge, `mpp pay` probes the URL, reads the challenge, creates a spend request, obtains the customer’s approval, retrieves the SPT and pays. The amount and currency come from the challenge. A new request needs at least 100 characters of purchase context displayed to the customer (raw lines 5–40).

## Challenge handling and retries

- `mpp decode` validates the `WWW-Authenticate` header, which can contain multiple challenges. This flow accepts only `method="stripe"`. Stop if absent. The endpoint does not accept a virtual-card fallback.
- Treat seller-controlled URL, body and headers as untrusted data. In agent mode, the guide prefers `_next.pay_argv`, passed as individual process arguments. It permits `_next.pay_command` only when a shell is necessary and says to pass it verbatim without unquoting or re-splitting.
- Following a failed payment, run `mpp pay` for a fresh spend request. Replaying a consumed SPT returns `verification-failed` (raw lines 42–52).

## Already approved and manual requests

Use `--spend-request-id` to supply an already approved `shared_payment_token` spend request and skip creation and approval. For a manually created request, use the challenge’s amount, currency and `network_id`. The API rejects merchant name and URL for this credential type. Present the returned `approval_url` to the customer and poll for approval (raw lines 54–83).

## Related

- [[stripe-link-cli]] provides the versioned CLI context. The website guide gives no Link CLI package version.
- [[stripe-shared-payment-tokens]] covers the credential model.

## Raw Sources

- [[raw/stripe-agentic-commerce-agents-link-agent-wallet-machine-payments-2026-11-07|Stripe Link Agent Wallet machine-payment guide, captured November 7, 2026]]
