---
title: "Stripe — MPP Payment Endpoint Builder (Quickstart)"
type: source
date_ingested: 2026-05-12
date_updated: 2026-12-29
original_format: notes
canonical_url: "https://docs.stripe.com/payments/machine/mpp"
raw_files:
  - "stripe-payments-machine-mpp-2026-12-29.md"
  - "stripe-payments-machine-mpp-2026-11-07.md"
  - "stripe-machine-payments-mpp-quickstart-2026.md"
tags: [stripe, machine-payments, mpp, hono, usdc, spt, tempo, quickstart, node]
---

## December 29, 2026 · MPP

Stripe’s MPP guide shows how to charge agents for API access through an HTTP `402` challenge and return the resource with a receipt after payment verification. The December guide lists a 0.01 OUSD stablecoin minimum and still identifies USDC.e as the token transferred on Tempo.

- Create a Stripe profile and use its `profile_` ID as `networkId`. The endpoint supports card Shared Payment Tokens (SPTs) by default, with a 0.50 USD minimum. For Tempo, create or fetch an account deposit address and configure `depositAddresses.tempo`.
- The example charges 0.50 USD for either method. Use `mppx.compose()` for different prices. Stripe-hosted fee sponsorship requires live mode Tempo, a deposit address and API key from the same account, and `hostedFeePayer: true`. It excludes Connect. Customers still sign and authorize payments.
- Use a sandbox key, `profile_test_` ID and sandbox Tempo address for Tempo testnet. Live validation can use real funds, and the manual Tempo command moves real funds with a live mode deposit address.

On November 7, 2026, lines 36 and 105 listed a 0.01 USDC minimum. On December 29, 2026, lines 36 and 105 list 0.01 OUSD. Both captures retain the 0.50 USD card minimum and identify USDC.e for Tempo transfers. For hosted fee sponsorship, November 7 line 158 specified `mppx` 0.9.2 or later. December 29 line 158 directs readers to `mppx@latest` without establishing a new minimum version. The Business Profiles lookup example switched from curl `-u` to Bearer authentication, while deposit address examples retained `-u` and changed the key placeholder. Both captures use `2026-07-29.preview` for these REST examples (lines 30–34, 113–129 and 230–235 in each). The examples establish no authentication requirement change.

Evidence — [[raw/stripe-payments-machine-mpp-2026-12-29|MPP, December 29]] · December 29, 2026, lines 23–36 for the profile and minimums, 62–97 for verification, 99–152 for payment methods and pricing, 154–172 for sponsorship and 174–237 for testing and live funds.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The May 12 and November 7, 2026 [[stripe|Stripe]] captures show how a server can accept Machine Payments Protocol (MPP) payments for API resources. The server returns an HTTP `402` challenge. An agent authorizes payment and retries with the credential for the selected rail. The verified payment path returns the resource with a receipt. The November diagram shows the server recording the payment as a Stripe PaymentIntent. The flow runs without a checkout UI. The challenge, retry, receipt and settlement represent different stages.

## November 7, 2026 Profile-backed Handler

The Node example uses `mppx`, Stripe, and a server-side Stripe secret key. Create a Stripe profile and supply its `profile_` ID as `networkId`. The sample derives a challenge signing secret from the Stripe secret key using HMAC and chooses `livemode` from the test-key marker. `stripe.create` supplies `defaultMethods()` to a shared handler. The Business Profiles and Crypto Deposit Addresses REST examples pin `2026-07-29.preview`. The shown Node SDK constructor has no explicit version pin.

The example supports card Shared Payment Tokens (SPTs) by default, without a crypto address. The SPT path uses an SPT credential. An agent paying with stablecoins uses a wallet. To enable Tempo, create or fetch an account-level deposit address through the Crypto Deposit Addresses API, store it, and supply it in `stripe.create` as `depositAddresses.tempo`. Stripe recommends keeping address creation and lookup off the core request path. The handler can use a configured recipient address across requests. The guide leaves the older PaymentIntent deposit-mode API's runtime status unresolved. Stripe describes off-ramping supported stablecoin payments into the seller's Stripe balance.

The captured minimums are **0.50 USD for card SPTs** and **0.01 USDC for stablecoin payments**. Tempo transfers use USDC.e. The common handler example charges 0.50 USD for either enabled method. The guide uses `mppx.compose()` when prices differ by method.

## Account Availability and Fee Sponsorship

The November MPP guide refers availability to the separate [[source-stripe-machine-payments|Machine Payments overview]]. That November overview describes enabling **Stablecoins and Crypto** in the Dashboard, followed by Stripe review and approval before activation. It routes non-US SPT businesses to supported-country guidance and describes a stablecoin access-request route outside the US. Its US stablecoin text excludes New York. The older, separate May [[source-stripe-machine-payments-mpp|MPP integration guide]] instead describes US legal entities and excludes both New York and Texas for crypto. These are dated availability statements. They leave specific merchant access unverified.

The November MPP guide describes optional Stripe-hosted Tempo fee sponsorship with `mppx` 0.9.2 or later, `hostedFeePayer: true`, live mode, and a Tempo deposit address and API key belonging to the same account. Customers still sign and authorize. The overview documents general Machine Payments support for Connect. The dedicated MPP sponsorship feature excludes Connect.

## Testing and Live Funds

November documents `mppx validate` for discovery, challenges, error handling and full-flow checks. Its sandbox uses a sandbox API key and a `profile_test_` ID. For the Tempo path, provide a deposit address from the same sandbox. The shown `stripe.create` integration configures Tempo testnet automatically in sandbox mode.

The manual SPT test uses a Link account and Link CLI to provision a one-time test SPT. These are steps in that manual test example. The separate manual Tempo example uses a wallet and Tempo CLI. The test request examples target `POST /paid`; the shared code example exports a handler. Live validation can make real-fund round trips, and the manual Tempo example moves real funds if it uses a live mode deposit address.

The separate May integration guide describes `simulate_crypto_deposit` for sandbox PaymentIntents on its deposit-mode path because those sandbox PaymentIntents do not monitor testnets. November's sandbox Tempo address and validation instructions belong to its configured-address path. They leave the simulator's current status and monitoring in other integrations unverified.

## May 12, 2026 Structured Quickstart

The earlier capture is formatted from the structured quickstart UI. It requires crypto payins enabled on the Stripe account and pins the Stripe SDK client to `2026-03-04.preview`. The TypeScript example uses Hono and `@hono/node-server`, and generates a random 32-byte challenge secret.

- **`GET /crypto/paid`** uses the testnet `PATH_USD` token (`0x20c0000000000000000000000000000000000000`) and a one-dollar Tempo charge. For the initial request, the sample creates a deposit-mode crypto PaymentIntent, reads the Tempo recipient from its deposit details, and saves it in a five-minute NodeCache. On retries, `Credential.extractPaymentScheme` detects the scheme, `Credential.fromRequest` reads the challenge recipient, and cache membership gates reuse. The example throws for an uncached recipient or missing deposit details. The guide suggests a distributed cache for production.
- **`GET /spt/paid`** uses a separate `mppxStripe.charge` configuration for cards and Link and charges one USD. The starter's `networkId: 'internal'` is example-specific. The separate May guide shows `profile_test_` for sandbox SPT and `profile_` for live SPT.

The sample routes return an HTTP `402` challenge or the resource with a receipt. Both captured examples leave actual credential execution, account access, fee sponsorship, capture, balance availability and payout unverified.

## Detail Locators

- November raw lines 5–36 and 62–97 describe the payment sequence, identity and shared handler.
- November raw lines 99–172 describe SPT and Tempo configuration, method-specific amount limits and fee sponsorship.
- November raw lines 174–237 describe validation, manual tests, sandbox setup and live-funds scope.
- May raw lines 18–30 and 47–128 cover account enablement, the preview client, and PaymentIntent-derived recipient and cache handling. Lines 130–205 cover the separate Hono routes.

## Related Pages

- [[stripe-machine-payments]] — protocol, credential and availability distinctions
- [[source-stripe-machine-payments-mpp]] — separate May integration guide, including deposit-mode PaymentIntent simulation and sandbox/live profiles
- [[source-stripe-machine-payments]] — product overview, dated geographic scope and Stablecoins and Crypto approval

## Raw Sources

- [[raw/stripe-payments-machine-mpp-2026-12-29|December 29, 2026 · MPP]]

- [[raw/stripe-payments-machine-mpp-2026-11-07|2026-11-07 MPP implementation guide]]
- [[raw/stripe-machine-payments-mpp-quickstart-2026|2026-05-12 structured Hono quickstart capture]]
