---
title: "Stripe — Machine Payments"
type: source
date_ingested: 2026-05-12
date_updated: 2026-12-29
original_format: notes
canonical_url: "https://docs.stripe.com/payments/machine"
raw_files:
  - "stripe-payments-machine-2026-12-29.md"
  - "stripe-payments-machine-2026-11-07.md"
  - "stripe-machine-payments-2026.md"
tags: [stripe, machine-payments, mpp, x402, agentic-commerce, usdc, stablecoin, frontier, base, solana, tempo]
---

## December 29, 2026 · Machine payments

Businesses can charge agents per API call or service through MPP for cards or stablecoins and x402 for stablecoins. The server challenges the agent for a valid payment credential, and Stripe settles the payment in fiat to the business’s Stripe balance.

- MPP card payments require a Shared Payment Token (SPT) with usage and expiration limits and have a 0.50 USD minimum. The stablecoin minimum is 0.01 OUSD. MPP sessions allow sub-cent charges with a 0.01 OUSD minimum settlement.
- Before building with OUSD, review Open Standard’s geographic restrictions and prohibited uses. US stablecoin acceptance excludes New York. Businesses outside the US can email `machine-payments@stripe.com` with their Stripe account ID to request access in 30+ countries. Enable Stablecoins and Crypto in the Dashboard. Activation follows Stripe approval.

> [!warning] Contradiction
> The December overview’s glossary says Tempo transfers use USDC.e, while its MPP table lists both OUSD and USDC.e for Tempo. The overview does not explain how OUSD transfers on Tempo are handled. (L26, L45)

On November 7, 2026, Stripe stated both the stablecoin payment minimum and MPP session settlement minimum as 0.01 USDC and listed only USDC.e on MPP Tempo and USDC on MPP Solana and x402 Base (L26–28, L45–49). On December 29, 2026, it stated both minimums as 0.01 OUSD, added OUSD alongside each previous currency and directed readers to check Open Standard’s restrictions before building (L26, L43–53). The 0.50 USD SPT minimum, sub-cent session charging and Stripe’s geographic access and approval steps were unchanged (November L26–28, L51–56 and December L26, L49–58).

Evidence — [[raw/stripe-payments-machine-2026-12-29|Machine payments, December 29]] · Features L24–27, Accept card payments L33–37, Accept stablecoin payments L39–58, Submit your integration L60–71 and Integration guides L73–81.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/machine

The November 7, 2026 overview describes how businesses accept programmatic payments from agents for API calls and services. The seller’s server returns a payment challenge, the agent presents a valid credential, and Stripe settles the payment in fiat to the seller’s Stripe balance. MPP supports cards and stablecoins, while x402 supports stablecoins.

- MPP card payments use Shared Payment Tokens (SPTs), which grant an agent limited use of a customer’s payment method through the business’s Stripe profile. Each grant has usage and expiration limits. SPTs support all Stripe-supported currencies and are available to businesses in every US state. Businesses outside the US are directed to the supported-country list. A crypto wallet is not a universal prerequisite for agents. (L33–39)
- The minimum is 0.50 USD for SPT card payments and 0.01 USDC for stablecoin payments. MPP sessions allow sub-cent usage charges with a minimum settlement of 0.01 USDC. (L26–28)
- The overview lists MPP with USDC.e on Tempo and USDC on Solana, and x402 with USDC on Base. (L43–49)
- US stablecoin availability excludes New York. Businesses outside the US can request access in 30+ countries by emailing `machine-payments@stripe.com` with their Stripe account ID. Businesses enable Stablecoins and Crypto in the Dashboard. The payment method becomes active after Stripe reviews and approves the request. (L51–56)
- The overview covers Connect platforms across all charge types. Refunds are available through the Refunds API and Dashboard. The November overview does not confirm the May description of refund destinations or unique deposit addresses per payment. (L24–29)
- To submit a completed integration for Stripe Directory listing, email `machine-payments@stripe.com` with the business name, Stripe account and profile IDs, a link to `llms.txt`, links to any agent skills, accepted payment methods (SPTs, stablecoins or both), and one to three example prompts. (L58–69)
- The MPP and x402 implementation guides and starter code are linked at L18 and L71–79.

> [!warning] Contradiction
> The May entry describes US-only availability, excludes both New York and Texas for stablecoins, and labels Tempo payments as USDC. The November overview directs non-US businesses to SPT country guidance or a stablecoin access request, excludes only New York for US stablecoin acceptance, and labels Tempo MPP payments as USDC.e. These dated descriptions do not establish live account eligibility. (L37–56)

- [[stripe]]

## Summary

"Frontier" product enabling machine-to-machine payments — agents pay for API calls/services programmatically using crypto (USDC) or Stripe card networks. Settles in fiat in Stripe balance.

## Two Perspectives

| | Use case |
| --- | --- |
| **Sellers** | Pay-per-use API billing (≥ 0.01 USDC); paywall for data/content |
| **Agents** | No account/API key needed — just a crypto wallet; pay per invocation |

## Features

- Settles in fiat in Stripe balance (same metrics/reporting/payouts as other Stripe payments)
- Refunds: stablecoin refunds go to "From" wallet address
- Microtransactions: min 0.01 USDC
- Privacy: unique deposit address per payment
- US only: SPT card payments nationwide (US legal entity); stablecoin: all states except NY and TX

## Supported Networks

| Network | Protocol | Currency |
| --- | --- | --- |
| Base | x402 | USDC |
| Solana | MPP | USDC |
| Tempo | MPP | USDC |
| Stripe card networks | MPP | Stripe currencies |

## Two Protocols

- **MPP (Machine Payments Protocol)**: works with Solana, Tempo, and Stripe card networks
- **x402**: HTTP payment protocol for Base/USDC

## Related Pages

- [[stripe-machine-payments]] — concept page
- [[stripe-agentic-commerce]] — broader agentic commerce context

## Raw Sources

- [[raw/stripe-payments-machine-2026-12-29|December 29, 2026 · Machine payments]]

- [[raw/stripe-payments-machine-2026-11-07|payments/machine · 2026-11-07]]

- [[stripe-machine-payments-2026]] — formatted from structured UI text (machine payments overview)
