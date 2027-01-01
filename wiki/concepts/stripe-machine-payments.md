---
title: "Stripe Machine Payments"
type: concept
category: technology
tags: [stripe, machine-payments, mpp, x402, agentic-commerce, usdc, stablecoin, frontier, base, solana]
---

## Overview

Stripe Machine Payments ("Frontier") enables **machine-to-machine payments** — AI agents pay for API calls and services programmatically using supported stablecoins or Stripe card networks. Payments settle in fiat directly into the seller's Stripe balance.

## Two Roles

**Sellers**: charge for API resources or services. The November MPP guide lists minimums by rail.

**Agents**: the stablecoin rail uses a wallet, while the SPT rail uses a Shared Payment Token credential. The November MPP guide's manual SPT test uses a Link account and Link CLI for a one-time test token. See [[source-stripe-machine-payments-mpp-quickstart]].

## Supported Networks and Protocols

The [[source-stripe-machine-payments#December 29, 2026 · Machine payments|December 29 guide]] lists OUSD on all three networks. Check Open Standard’s geographic restrictions and prohibited uses before integrating OUSD. The Tempo table lists OUSD and USDC.e, but the transfer description names only USDC.e and leaves OUSD handling unresolved.

| Network | Protocol | Currency |
| --- | --- | --- |
| Base | x402 | OUSD, USDC |
| Solana | MPP | OUSD, USDC |
| Tempo | MPP | OUSD, USDC.e |
| Stripe card networks | MPP | Stripe currencies |

**MPP** (Machine Payments Protocol): multi-network; covers Solana, Tempo, and Stripe card networks.

**x402**: The November 2026 guide uses Base mainnet (`eip155:8453`), USDC, an authenticated CDP facilitator and an upfront Stripe address resource as static `payTo`. It records the settled transaction on a `transaction_verification` PaymentIntent. Its separate sandbox uses Base Sepolia (`eip155:84532`) and the public x402 facilitator. Live `purl` testing moves real funds. The May Hono quickstart used a dynamic deposit-mode Intent and cache-validated retry addresses. See [[source-stripe-machine-payments-x402-quickstart]].

**USDC contract addresses for November 2026 crypto PaymentIntent `transaction_verification`:** The May same-URL historical guide lists the same addresses for `deposit` mode. The November Machine Payments protocol table labels Tempo MPP as USDC.e and routes Base USDC to x402. A separate `2026-10-28.endive` Tempo deposit-address creation example shows `livemode: false` and `token_currency: usdc` with contract `0x20c0000000000000000000009e8d7eb59b783726`. These scoped examples leave interoperability and migration unverified. See [[source-stripe-machine-payments-x402-quickstart]].

| Network | Contract |
| --- | --- |
| Tempo | `0x20c000000000000000000000b9537d11c60e8b50` |
| Base | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |
| Solana | `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v` |

- [[source-stripe-machine-payments-x402-quickstart#Token and API operation scope]] — separate November 2026 Create Deposit Address REST contract for network and Customer scoping.

## Key Features

- **Minimums in the November MPP guide**: 0.50 USD for card SPTs and 0.01 USDC for stablecoins.
- **Fiat settlement**: Stripe describes off-ramping supported stablecoin payments into Stripe balance. The May overview describes standard reporting and multicurrency payouts.
- **Deposit addresses and privacy**: The May overview describes a unique address per payment and reduced on-chain visibility for its deposit flow. The May MPP example creates a Tempo address with a deposit-mode PaymentIntent. The November MPP handler uses a separately provisioned or fetched account-level Tempo address, and the November x402 walkthrough uses a precreated static Base recipient. See [[source-stripe-machine-payments-mpp-quickstart]] and [[source-stripe-machine-payments-x402-quickstart]].
- **Refunds**: The May overview describes returning stablecoin refunds to the sender wallet.
- **Eligibility**: The May overview describes nationwide SPT card and wallet acceptance for developers with a US legal entity and excludes New York and Texas for stablecoins. The May x402 webpage describes US-only stablecoin acceptance. The November overview routes non-US SPT businesses to supported-country guidance. The November x402 guide and Machine Payments overview describe US stablecoin availability except New York and an access-request route covering 30+ countries outside the US. Access is subject to eligibility and Stripe approval.

## MPP Implementation (`mppx` library)

HTTP 402 middleware pattern: `Mppx.create({ methods, secretKey })` → `mppx.charge({ amount, currency })(request)` → return `result.challenge` (402) or `result.withReceipt(content)`.

**May 2026 examples**: The Hono quickstart derives and caches a Tempo recipient from a crypto deposit-mode PaymentIntent and uses the dated `2026-03-04.preview` client. It has a separate SPT handler. The separate May integration guide uses `simulate_crypto_deposit` for its sandbox deposit-mode PaymentIntents and uses `profile_test_` or `profile_` for sandbox or live SPT examples.

**November 2026 example**: `stripe.create` takes the merchant's Stripe profile ID as `networkId` and its default handler supports SPT. `defaultMethods()` adds Tempo when supplied with a separately managed deposit address. Use a sandbox key and profile for test validation, with a sandbox Tempo address for the Tempo path. Hosted Tempo fee sponsorship is live-only, uses `mppx` 0.9.2 or later and a deposit address from the API key's account, and excludes Connect. The November product overview's general Connect support has broader scope.

**Agent-side testing**: The November guide's manual examples use Link CLI for a one-time test SPT and a Tempo wallet for the stablecoin rail. At `@stripe/link-cli@0.13.0`, `link-cli mpp pay` can run the Stripe HTTP `402` flow from challenge parsing through approval, SPT retrieval, credential signing, and request retry. Live validation can use real funds. See [[source-stripe-machine-payments-mpp-quickstart]] for setup and testing scope.

- [[source-stripe-agentic-commerce-monetize-mcp]] — November 2026 experimental MCP server guide for one-time MPP payments on a separate HTTP endpoint and merchant browser fallback.

## Relationship to Other Products

- [[stripe-agentic-commerce]] — broader agent commerce context (ACS, RequestedSession, OCA)
- [[stripe-stablecoin-payments]] — stablecoin payment acceptance on Stripe

## Sources

- [[source-stripe-machine-payments#November 2026 · payments/machine]] — May and November 2026 machine payments overviews covering agent credentials, payment minimums, network currencies, geographic access and Directory submission.

> [!warning] Contradiction
> The May source’s US-only framing, New York and Texas stablecoin exclusions and Tempo USDC label differ from the November overview’s non-US access routes, New York-only US exclusion and Tempo USDC.e label. See [[source-stripe-machine-payments#November 2026 · payments/machine]].

- [[source-stripe-payments-machine-mpp-collect-customer-information]] — November 2026 MPP endpoint guide covering fulfillment validation, deferred Customer association and SPT billing details.
- [[source-stripe-payments-machine-mpp-sessions]] — November 2026 MPP sessions guide for Tempo escrow, per-event streaming charges, whole-cent settlement and sub-cent forfeiture.

- [[source-stripe-machine-payments]] — overview: seller/agent use cases, networks, protocols, geo restrictions
- [[source-stripe-machine-payments-mpp]] — MPP implementation: mppx library, crypto + SPT payment flows, PaymentIntent, testing with link-cli
- [[source-stripe-machine-payments-mpp-quickstart]] — May 2026 structured Hono quickstart and November 2026 MPP guide with a Stripe profile, default SPTs, configured Tempo addresses, fee sponsorship limits and sandbox/live testing.
- [[source-stripe-machine-payments-x402-quickstart]] — November x402 full guide for static Base USDC receipt, transaction-verification recording and live/sandbox testing, alongside the May dynamic deposit-mode quickstart. Distinguishes Tempo verification-table and non-live deposit-address examples.
- [[source-stripe-machine-payments-x402]] — May 2026 x402 webpage on deposit-mode capture, simulator testing, token contracts and CDP mainnet. For the separate November Base Sepolia public-facilitator test and transaction verification, see [[source-stripe-machine-payments-x402-quickstart]].
- [[source-github-link-cli]] — Link CLI `0.13.0` implementation of the Stripe MPP agent payment flow

- [[source-stripe-agentic-commerce-agents-link-agent-wallet-machine-payments]] — November 2026 Link Agent Wallet guide for buyer-side Stripe MPP challenges, SPT approval, retry and continuation handling.

## December 2026 documentation

- [[source-stripe-payments-machine-mpp-tax#December 29, 2026 · Use Stripe Tax with machine payments|Use Stripe Tax with machine payments]] — December 2026 Stripe Tax guide for MPP sellers covering active registrations, tax-exclusive calculation before the challenge, tax-inclusive calculation after credential submission and recording on PaymentIntent success.

- [[source-stripe-agentic-commerce-monetize-mcp#December 29, 2026 · Monetize your Model Context Protocol (MCP) server|Monetize your Model Context Protocol (MCP) server]] — December 2026 experimental MCP guide for one-time MPP purchases, including how Connect charge type affects the SPT network ID.

- [[source-stripe-machine-payments#December 29, 2026 · Machine payments|Machine payments]] — December 2026 Stripe machine payments overview for MPP and x402, covering OUSD network listings, payment and settlement minimums, and access checks.

- [[source-stripe-machine-payments-mpp-quickstart#December 29, 2026 · MPP|MPP]] — Stripe MPP endpoint guide for card SPTs and Tempo, including December 2026 minimums, hosted fee sponsorship and sandbox testing.
- [[source-stripe-payments-machine-mpp-sessions#December 29, 2026 · Accept streaming payments|Accept streaming payments]] — December 2026 Stripe MPP sessions guide for OUSD escrow on Tempo, per-event billing and whole-cent settlement.
