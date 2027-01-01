---
title: "Stripe Issuing cards for agents"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/agents"
raw_files:
  - "stripe-issuing-agents-2026-12-29.md"
  - "stripe-issuing-agents-2026-11-07.md"
tags: [stripe, issuing, agents, shared-payment-tokens]
---

## December 29, 2026 · Issuing for agents

Stripe Issuing lets you give agents card-backed credentials for controlled purchases. For budget tracking, count only approved authorizations and reconcile settled amounts against the originating orders.

- Set card or cardholder controls before purchase. Limits apply per authorization or over fixed intervals. Date-based intervals start at midnight UTC, with weeks beginning Sunday and months beginning on the first. The airline and hotel restriction is a travel-agent example.
- Respond to `issuing_authorization.request` within 2 seconds. Otherwise Stripe uses Dashboard Issuing timeout settings or Autopilot if configured. Submit any dispute within 110 days of transaction clearing to avoid expiry.

November 7, 2026 directed businesses to apply and platforms to contact Stripe, described rolling limits and card-default fallback, and moved from dispute creation to monitoring (lines 40–41, 77–85, 92, 291–299). December 29, 2026 directs both to request preview access, specifies fixed UTC intervals and configured timeout decisions, requires filtering approved authorizations for budgets and explains separate dispute submission and expiry (lines 11–22, 46–47, 80, 95, 203, 302–309).

Evidence — [[raw/stripe-issuing-agents-2026-12-29|Issuing for agents, December 29]] · How an agent can pay, lines 25–38. Supported use cases and capabilities, lines 40–61. Spend controls and real-time authorization, lines 65–95. Budget tracking, reconciliation and disputes, lines 199–235 and 255–322.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

[[stripe|Stripe]] Issuing for agents describes using a Stripe-issued card to fund controlled agent purchases. The browser route uses virtual card credentials, with lifecycle controls for single-use cards. Programmatic MPP or UCP checkout instead uses a scoped [[stripe-shared-payment-tokens#Agent Flow|Shared Payment Token]] derived from the Issuing card for the seller. The guide also names Visa or Mastercard agentic network tokens. Stripe MCP Cardholder and Card creation depends on account access to Issuing create methods (raw lines 9–32 and 53–58).

Own-business programs use per-agent cards and controls, with Dashboard application. Platform Issuing routes access through Stripe and describes issuing commercial or consumer cards, cardholder-configured controls and platform-wide transaction visibility. The guide describes card or Cardholder spending controls, merchant category restrictions, single-use invalidation and integrator-owned webhook decisions. Its Radar capability is opt-in (raw lines 34–51 and 60–85).

## Authorization and monitoring

In the described real-time flow, the integrator listens for `issuing_authorization.request` and the guide states a two-second default before fallback to the card's default rules. The examples compare merchant and amount to the task budget and consider fraud signals and velocity. Treat the stated default in this guide's scope. See [[stripe-issuing#Authorizations and transactions|Issuing authorization and capture]] and [[source-stripe-api-issuing-authorizations-object#December 2024 Acacia Issuing network fallback authorizations|separately documented network fallback]] (raw lines 88–153).

The guide illustrates listing transaction history, setting a flagged Card `inactive`, monitoring Authorization events against budget and reconciling later Transaction amounts with order metadata. An `issuing_authorization.created` event is a monitoring input. Check approval separately and use Transaction records for captured amounts. The example's typical settlement timing is not a guaranteed completion time. See [[source-stripe-api-issuing-transactions|Issuing Transactions]] (raw lines 155–259).

## Amount mismatches and dispute boundaries

A changed amount can reflect tips, partial orders or errors. The guide compares authorization and transaction amounts and illustrates flagging or disputing an overcharge. Its create example combines `evidence.reason=canceled` with `incorrect_amount` evidence fields and illustrates a later won update. Use the separate [[source-stripe-api-issuing-disputes-create|Issuing Dispute Create]] and [[source-stripe-api-issuing-dispute-submit|Submit]] contracts for reason/evidence and submission requirements. The guide's figures and fixture do not establish valid submission or recovery (raw lines 261–312).

## Raw Sources

- [[raw/stripe-issuing-agents-2026-12-29|December 29, 2026 · Issuing for agents]]

- [[raw/stripe-issuing-agents-2026-11-07|November 7, 2026 capture]]
