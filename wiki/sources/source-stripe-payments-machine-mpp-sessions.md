---
title: "Stripe — Accept streaming payments with MPP sessions on Tempo"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/machine/mpp/sessions"
raw_files:
  - "stripe-payments-machine-mpp-sessions-2026-12-29.md"
  - "stripe-payments-machine-mpp-sessions-2026-11-07.md"
tags: [stripe, machine-payments]
---

## December 29, 2026 · Accept streaming payments

Stripe’s December 29, 2026 MPP sessions guide describes an agent locking OUSD in Tempo escrow and a server charging for streamed output in increments as small as 0.000001 OUSD. The server settles accumulated usage to its Stripe balance in whole cents.

- Satisfy the MPP prerequisites first. The gasless example uses `2026-07-29.preview` and requires a Tempo deposit address belonging to the same account as the Stripe API key. Connect integrations cannot use `hostedFeePayer` (L38–40, L54–65, L106–128).
- After Tempo confirms settlement, the server creates a `PaymentIntent` with `transaction_verification`. Stripe rounds the on-chain amount down to the cent for verification. Any sub-cent remainder is forfeited, including at session close. Choose a whole-cent settlement threshold divisible by the unit price (L24–36, L44, L132).
- For `text/event-stream` responses, `mppx` charges per event. The CSV example charges 0.001 USD per row and settles every 0.01 USD (L132–172).

> [!warning] Contradiction
> The Stripe Machine Payments overview names USDC for crypto payments. The December 29 guide names OUSD specifically for Tempo MPP sessions. Verify the intended deposit asset before funding a session. This capture does not establish a live asset migration or a change across other payment flows.

On November 7, 2026, the guide named USDC for the Tempo deposit and minimum usage increment (L9, L24, L44). On December 29, 2026, it names OUSD in all three places (L9, L24, L44). Both captures retain the 0.000001 token increment, 0.01 USD minimum recorded by a `PaymentIntent`, and `2026-07-29.preview` API version (L9, L44, L61, L107 in each). The deposit request’s code fence changed from `bash` to `curl` without changing the request (L58–63 in each).

Evidence — [[raw/stripe-payments-machine-mpp-sessions-2026-12-29|Accept streaming payments, December 29]] · Understand session behavior, L24–36. Use a coding agent, L44. Configure Stripe and mppx, L106–128. Create the MPP Session, L132–177.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-payments-machine-mpp-sessions-2026-12-29|December 29, 2026 · Accept streaming payments]]

- [[raw/stripe-payments-machine-mpp-sessions-2026-11-07|payments/machine/mpp/sessions · 2026-11-07]]
