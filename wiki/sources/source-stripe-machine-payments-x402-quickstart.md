---
title: "Stripe — x402 Payment Endpoint Builder (Quickstart)"
type: source
date_ingested: 2026-05-12
date_updated: 2026-11-30
original_format: notes
canonical_url: "https://docs.stripe.com/payments/machine/x402"
raw_files:
  - "stripe-api-crypto-deposit-address-create-2026-11-07.md"
  - "stripe-payments-machine-x402-2026-11-07.md"
  - "stripe-machine-payments-x402-quickstart-2026.md"
tags: [stripe, machine-payments, x402, base, usdc, facilitator, hono, quickstart, node]
---

## Summary

The November 7, 2026 x402 guide covers Base USDC acceptance using a precreated Stripe deposit address and recording a crypto PaymentIntent after on-chain settlement. The May 12, 2026 structured Hono/TypeScript quickstart used an upfront deposit-mode PaymentIntent and dynamic recipient selection. These are distinct workflows for the same documentation URL.

## November 7, 2026 guide

- **Eligibility.** The guide requires an approved **Stablecoins and Crypto** payment method requested in Stripe Dashboard. It suggests a separate payment method configuration when limiting stablecoins or crypto to machine payments. The guide and the November Machine Payments overview describe US availability except New York and an access-request route for businesses in 30+ countries outside the US. The request route leaves account approval unverified. The May Machine Payments overview excluded New York and Texas, and the May historical x402 webpage described US-only acceptance.
- **Recipient and facilitator.** The live example uses `POST /v1/crypto/deposit_addresses` with `network=base` and `2026-05-27.preview`. It creates the address ahead of time, outside the core request path, and uses it as static `payTo`. The Hono `GET /paid` example uses the `exact` payment scheme, an authenticated Coinbase Developer Platform (CDP) facilitator and Base mainnet (`eip155:8453`). It charges 0.01 USD in USDC per request. The guide routes card acceptance to MPP.
- **Challenge, settlement and recording.** The intended diagram shows an HTTP 402 challenge with payment requirements, a retry with a payment credential, facilitator verification and on-chain settlement, then Stripe returning a confirmed PaymentIntent before resource delivery. The worked route is protected by facilitator verification and settlement. The separate `onAfterSettle` hook requires `result.success` and a transaction hash. It submits a crypto PaymentIntent in `transaction_verification` mode with `confirm: true`, `allowed_payment_method_types: ["crypto"]`, the Base network and transaction hash. It uses the hash as its idempotency key and logs the returned Intent ID. The shown hook has no explicit Stripe status or recovery check, so the sample leaves an independently verified Stripe recording gate, exactly-once delivery, balance availability and payout unproven.
- **Amount conversion.** The hook divides atomic USDC units by 10,000, rounds to integer USD cents and skips recording below one rounded cent. Some positive sub-cent values round to one cent. This conversion and the route's fixed 0.01 USD price describe the example.
- **Live versus sandbox.** The guide warns that live `purl` testing moves real funds. Its separate Stripe sandbox route uses Base Sepolia (`eip155:84532`), test USDC and the public x402 facilitator without CDP signup. The payment is recorded through the transaction-verification flow. The guide specifies `2026-05-27.preview` for the transaction-verification client and shows `2026-07-29.preview` for sandbox address creation. It gives no separate sandbox PaymentIntent API version.

## Token and API operation scope

The November guide's USDC table covers crypto PaymentIntents in `transaction_verification` mode and lists Tempo, Base and Solana. The May historical webpage shows the same three contracts for `deposit` mode. The November Machine Payments protocol table lists Tempo with MPP / USDC.e, Solana with MPP / USDC, and Base with x402 / USDC. The worked x402 route here uses Base USDC.

The November transaction-verification table labels the Tempo contract `0x20c000000000000000000000b9537d11c60e8b50` as USDC. The separate [Create a Crypto Deposit Address reference](https://docs.stripe.com/api/crypto/deposit-address/create) describes addresses reusable across PaymentIntents. It shows a Tempo create request with `2026-10-28.endive` and an example response with `livemode: false`, `token_currency: usdc` and contract `0x20c0000000000000000000009e8d7eb59b783726`. The examples differ in operation, version and example scope. They leave token migration, interchangeability and support in other environments unverified.

The separate [2026-11-07 Create API capture](https://docs.stripe.com/api/crypto/deposit-address/create) documents `POST /v1/crypto/deposit_addresses` for the authenticated merchant. Pass `network` as `base`, `solana`, or `tempo`. Setting the optional `customer` scopes the address to receiving funds from that Customer. With the parameter omitted, the API says it can receive funds from any customer. The endpoint returns a `crypto.deposit_address` reusable across PaymentIntents. See API lines 7–16 and 38–60.

## May 12, 2026 structured quickstart

The May structured quickstart documents Hono middleware with crypto payins enabled and a `2026-03-04.preview` Stripe client. Its worked middleware example uses Base Sepolia, a test facilitator and `purl`. Its production guidance allows a self-run or trusted third-party facilitator.

### May quickstart comparison with MPP

| | MPP (Tempo) | x402 (Base) |
| --- | --- | --- |
| Network | Tempo (`tempo`) | Base Sepolia (`eip155:84532`) |
| Packages | `mppx/server` | `@x402/hono`, `@x402/evm/exact/server`, `@x402/core/server` |
| Middleware | `Mppx.create` + `mppx.charge` | `paymentMiddleware` + `x402ResourceServer` |
| Facilitator | Not needed | Required (`FACILITATOR_URL`); verifies proofs on-chain |
| Payment header | `Authorization` header | Base64-encoded `paymentHeader` → `decoded.payload.authorization.to` |
| Test tool | `npx mppx http://...` | `purl http://...` |

### May facilitator

External service that verifies x402 payment proofs and settles transactions on-chain. For testing: x402.org testnet. For production: run your own or use a trusted third-party.

### May middleware configuration

```js
paymentMiddleware(
  {
    "GET /paid": {
      accepts: [{
        scheme: "exact",         // exact-amount payment
        price: "$0.01",
        network: "eip155:84532", // Base Sepolia testnet
        payTo: createPayToAddress,
      }],
    },
  },
  new x402ResourceServer(facilitatorClient).register("eip155:84532", new ExactEvmScheme())
)
```

### May deposit address flow

The TypeScript example extracts the recipient from the base64 retry `paymentHeader` and rejects addresses missing from its cache. Otherwise, it creates a crypto PaymentIntent in `deposit` mode with `deposit_options.networks: ["base"]` and gets a fresh address from `next_action.crypto_display_details.deposit_addresses.base.address`. The NodeCache example uses a five-minute TTL and recommends a distributed cache for production. The May overview's per-payment address privacy claim belongs to this dated dynamic-address context.

The separate May [[source-stripe-machine-payments-x402|same-URL x402 webpage]] describes Stripe automatically capturing a deposit-mode PaymentIntent when it observes on-chain settlement. It points to CDP for mainnet and says sandbox deposit-mode PaymentIntents do not monitor testnets. For that historical path the page refers to `simulate_crypto_deposit`. The November public-facilitator test instead uses Base Sepolia payments and transaction-verification recording.

## Related Pages

- [[stripe]]
- [[stripe-machine-payments]] — protocol, network and eligibility scope
- [[source-stripe-machine-payments-mpp-quickstart]] — MPP Tempo variant
- [[source-stripe-machine-payments-x402]] — distinct May webpage with deposit-mode automatic capture and simulator guidance

## Raw Sources

- [[raw/stripe-api-crypto-deposit-address-create-2026-11-07|2026-11-07 Create a Crypto Deposit Address API reference]]
- [[raw/stripe-payments-machine-x402-2026-11-07|November 7, 2026 full x402 guide]] — lifecycle at lines 24–39, Base address and middleware at 54–136, recording and amount guard at 141–189, live exercise at 192–214, transaction-verification token table at 216–224, and sandbox at 226–281.
- [[raw/stripe-machine-payments-x402-quickstart-2026|May 12, 2026 structured x402 quickstart]] — original source formatted from the quickstart UI, including the full Hono server code.
- [[raw/stripe-machine-payments-x402-2026|May 12, 2026 historical x402 webpage]] — separate corroborating capture, including deposit-mode automatic capture at line 8 and distinct simulator, mainnet facilitator and token guidance at lines 188–231.
