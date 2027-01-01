---
title: "Stripe — Payments Handler for UCP"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/protocols/ucp/stripe-payments-handler"
raw_files:
  - "stripe-agentic-commerce-protocols-ucp-stripe-payments-handler-2026-12-29.md"
  - "stripe-agentic-commerce-protocols-ucp-stripe-payments-handler-2026-11-07.md"
tags: [stripe, ucp, agentic-commerce, payment-handler, shared-payment-token, wallets]
---

## December 29, 2026 · Stripe Payments handler for UCP

Agents can tokenize card details or an eligible `PaymentMethod` belonging to their agent account and submit the resulting Shared Payment Token (SPT) as a card through `com.stripe.payments` in UCP checkout. This includes card-funded Link payments.

- Tokenization accepts only card-funded methods, including Apple Pay and Google Pay cards. It excludes Apple Pay merchant tokens. Direct wallet completion still uses `pk_payment_token` for Apple Pay and the separate `com.google.pay` handler for Google Pay.
- Confirm the seller-initiated commerce agreement before transacting. Bind the SPT to the checkout ID, use the checkout handler’s seller profile for `identity.access_token`, and match the checkout total and currency. Without `usage_limits.expires_at`, the SPT expires one hour after issuance.

On November 7, 2026, the guide excluded Link completion and described tokenizing card details (lines 9–11, 64–66, 287–296). On December 29, 2026, it documents card-funded Link through `PaymentMethod` tokenization, optional buyer signals and optional Payment Element collection (lines 62–65, 254, 303–305, 316–351). Both captures retain the card SPT completion flow and direct wallet routes (November 7 lines 307–345, 368 and December 29 lines 354–392, 415).

Evidence — [[raw/stripe-agentic-commerce-protocols-ucp-stripe-payments-handler-2026-12-29|Stripe Payments handler for UCP, December 29]] · December 29, 2026, Supported payment methods lines 56–65, Tokenize a PaymentMethod lines 316–352, Complete checkout lines 354–384, Complete with a wallet lines 386–442 and Security lines 464–475.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes seller advertisement and agent-side payment completion for [[ucp|Universal Commerce Protocol]] checkout. The seller advertises handlers and instruments in its UCP profile. The agent uses the checkout response’s handler configuration to collect payment. In a seller-owned card flow, the seller charges the Shared Payment Token (SPT). Stripe handles payment for Stripe-hosted checkout (raw lines 9–32, 50–66, 213–245).

## Handler and credential mapping

| Payment | Handler | Credential |
| --- | --- | --- |
| Card | `com.stripe.payments` | Send card details as `credential.type=pan` for tokenization. Submit the returned SPT to Complete Checkout as `credential.type=stripe_payment_token` (raw lines 247–305 and 307–337). |
| Apple Pay | `com.stripe.payments` | Submit the serialized wallet token as `pk_payment_token`. |
| Google Pay | `com.google.pay` | Submit the separate wallet’s `PAYMENT_GATEWAY` token directly. The guide describes this path for Stripe-hosted checkout. |

Wallet payments skip card tokenization. Apple Pay uses an eligible seller merchant identifier. Link can appear in the seller’s configuration, but this handler does not support Link payment completion (raw lines 9–11, 58–66, 174–211 and 339–395).

## Prerequisites, tokenization and completion

Enable the agent integration. The seller initiates an orchestrated commerce agreement and the agent approves it in the Dashboard before transacting. The live examples require live seller and agent profiles. For card tokenization use HTTPS and PCI-compliant collection, and keep the agent secret key on the server. Bind the token to the checkout ID, use the checkout handler’s seller profile for `identity.access_token`, and align the usage limit and currency with the checkout. The field table describes the profile as coming from discovery. The procedure and security sections explicitly select the checkout response. If expiry is omitted, the SPT expires one hour after issuance (raw lines 229–305 and 417–428).

Complete when the checkout is `ready_for_complete` and has a buyer email, using one selected instrument and the discovered handler ID. For a seller-owned card checkout, the seller creates and confirms a PaymentIntent for the total using the SPT and a restricted key with PaymentIntents write permission, then completes checkout on payment success. The seller example uses `2026-09-30.preview` (raw lines 213–227 and 307–337).

## Error handling and version locators

Check the profile, agent and seller modes, credential type and agreement if tokenization fails. Checkout errors appear in `messages`. The examples direct agents to ask for another card on `payment_declined`, another method on seller-owned `payment_failed`, or to supply the missing buyer data indicated by `path` before retrying (raw lines 397–415).

The live discovery example appears at raw lines 68–172 and uses UCP profile version `2026-01-23`. Stripe handler schemas use `2026-06-25`. The linked upstream guide uses `2026-08-25`. See raw lines 430–443 for schema and protocol references.

## Related

- [[source-stripe-ucp]] provides Stripe’s protocol overview.
- [[stripe-shared-payment-tokens]] and [[source-stripe-shared-payment-tokens]] cover the separate general SPT flow.

## Raw Sources

- [[raw/stripe-agentic-commerce-protocols-ucp-stripe-payments-handler-2026-12-29|December 29, 2026 · Stripe Payments handler for UCP]]

- [[raw/stripe-agentic-commerce-protocols-ucp-stripe-payments-handler-2026-11-07|Stripe UCP Payments handler guide, captured November 7, 2026]]
