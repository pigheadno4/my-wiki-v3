---
title: "Stripe — Accept streaming payments with MPP sessions on Tempo"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/machine/mpp/sessions"
raw_files:
  - "stripe-payments-machine-mpp-sessions-2026-11-07.md"
tags: [stripe, machine-payments]
---

## Overview

The November 7, 2026 guide describes how an agent authorizes a maximum deposit on Tempo and a server meters streamed output against that deposit in increments as small as 0.000001 USDC. The server periodically settles accumulated usage to its Stripe balance in whole cents.

## Key takeaways and detail locators

- The agent locks funds in on-chain escrow and submits a request with a voucher. Once usage reaches the configured threshold, the server settles on Tempo and creates a `transaction_verification` PaymentIntent after on-chain confirmation. The server’s operator signs settlements without needing to hold funds. (L24–34, L75–80)
- Stripe rounds the on-chain settlement amount down to the cent for PaymentIntent verification. Any sub-cent remainder is forfeited, including when a client closes a session. The guide recommends a whole-cent settlement amount evenly divisible by the unit price to avoid forfeiture during scheduled settlements. (L36, L44, L132)
- The deposit-address request and Node.js server example use `2026-07-29.preview`. The server uses the Stripe profile ID as `networkId`. A sandbox key sets `livemode` to `false` and selects Tempo testnet. Gasless transactions require a Tempo deposit address belonging to the same account as the API key. `hostedFeePayer` excludes Connect integrations. (L54–65, L106–128)
- `Store.memory()` supports a single process. The guide recommends a shared `AtomicStore` before production. (L123–126)
- The Hono example gates `POST /validate-csv` with `mppx.session`, suggests a 0.05 USD deposit, charges 0.001 USD per data row and schedules settlement every 0.01 USD. It emits one server-sent event per row. For `text/event-stream` responses, the middleware charges per event, handles the HTTP `402` challenge and session, and issues MPP receipts distinct from Stripe receipts. The guide includes a sandbox validation command. (L132–177)

## Related

- [[stripe]]
- [[stripe-machine-payments]]

## Raw Sources

- [[raw/stripe-payments-machine-mpp-sessions-2026-11-07|payments/machine/mpp/sessions · 2026-11-07]]
