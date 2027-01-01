---
title: "Stripe — Webhooks for Issuing and Treasury for platforms (legacy v1)"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/examples/webhooks"
raw_files:
  - "stripe-treasury-connect-legacy-v1-examples-webhooks-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide cataloged webhook events and their triggers for Issuing and legacy Treasury for platforms v1, including connected-account activity, authorization requests, money movement and Connect onboarding (L5–L24, L45–L89).

## Key takeaways and detail locators

- Stripe warned against building a new Treasury for platforms v1 integration because it lacked many v2 features. Viewing Treasury webhook events required signing in to a Stripe account with Treasury for platforms enabled (L9–L13).
- Connect webhooks covered activity on any connected account, including Issuing and Treasury events. The synchronous `issuing_authorization.request` required an endpoint explicitly subscribed to that event. An all-events subscription excluded it. `issuing_authorization.created` separately reported authorization creation (L19–L24).
- The Issuing table covered card, cardholder, dispute, transaction and top-up events. It marked `topup.created` as relevant only to Issuing-only integrations. `balance_transfer.created` described moving funds from acquiring to Issuing, and `balance.available` reflected both updated balances after the transfer (L25–L43).
- The Treasury table distinguished credit and debit reversal events, including initial credit granted on a debit reversal, and listed financial account creation, closure and feature status changes (L51–L58).
- Inbound transfers had separate creation, cancellation, failure and success events (L59–L62). Outbound payments and outbound transfers each had distinct creation, cancellation, failure, posting and return events, plus updates to expected arrival dates and tracking details (L63–L69, L70–L76).
- A push of funds by another account triggered `treasury.received_credit.created`. The `treasury.received_credit.failed` and `treasury.received_credit.succeeded` transitions applied only to check acceptance. A pull of funds by another account triggered `treasury.received_debit.created` (L77–L80).
- The guide listed `Account.updated`, `Persons.updated` and `Capability.updated` as possible Connect onboarding events (L82–L89).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-examples-webhooks-2026-11-07|treasury/connect/legacy/v1/examples/webhooks · 2026-11-07]]
