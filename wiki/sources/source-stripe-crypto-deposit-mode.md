---
title: "Stripe: Deposit Mode Stablecoin Payments"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/deposit-mode-stablecoin-payments"
raw_files:
  - "stripe-payments-deposit-mode-stablecoin-payments-2026-12-29.md"
  - "stripe-payments-deposit-mode-stablecoin-payments-2026-11-07.md"
  - "stripe-crypto-deposit-mode-2025.md"
tags: [stripe, stablecoin, crypto, usdc, deposit-mode, payment-intents, machine-payments]
---

## December 29, 2026 · Deposit mode stablecoin payments

The December 29, 2026 Stripe guide documents API-only USDC deposits on Tempo, Base and Solana. An overpayment of less than 1 USD completes the payment for the `PaymentIntent` amount without an automatic refund of the excess.

- Deposit mode requires access and `Stripe-Version: 2026-03-25.preview`. The guide covers businesses in US states except New York. Request **Stablecoins and Crypto** in the Dashboard and use a separate payment method configuration for machine payments alone. (L13–30)
- Confirm a `crypto` `PaymentIntent` with `mode=deposit` and select networks through `deposit_options.networks`. Show the customer the expected amount, network-specific address and supported tokens. Stripe automatically captures after on-chain settlement. (L9, L26–45, L50–95)
- Underpayments and excesses of 1 USD or more do not complete payment. Stripe cannot automatically match or return wrong-network, wrong-contract or expired deposits. Before refunding, verify the original sending address because customers using an exchange or omnibus wallet might be unable to recover funds. (L120–129)

> [!warning] Contradiction
> The existing Stripe Stablecoin Payments source list says “exact amount required.” December L123 documents a limited overpayment exception. The lifecycle also still describes `processing` followed by `succeeded` after validation, while L110 says the `PaymentIntent` otherwise remains in `requires_action` after describing validation or matching failures. The guide leaves that final condition unresolved. (L101–110)

November 7, 2026 required an exact amount and said Stripe could not automatically match or return any overpayment or underpayment (L122–123). December 29, 2026 documents acceptance of USDC excesses below 1 USD on Tempo, Base and Solana without automatically refunding the excess. Underpayments and excesses of at least 1 USD do not complete payment (L122–123). Both captures require `2026-03-25.preview` (L30).

Evidence — [[raw/stripe-payments-deposit-mode-stablecoin-payments-2026-12-29|Deposit mode stablecoin payments, December 29]] · Failure modes L120–123, Token and network support L133–139, Payment lifecycle L101–110 and Refunds L127–129.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/deposit-mode-stablecoin-payments

The November 7, 2026 guide describes API-only deposit mode for businesses in US states other than New York. Stripe returns deposit addresses for requested networks and automatically captures the PaymentIntent after the customer’s funds settle on-chain. The guide lists USDC on Tempo, Base and Solana.

- Deposit mode requires access. After setting up an account, request **Stablecoins and Crypto** in Dashboard payment method settings. The method stays **Pending** during review and becomes active after approval. For machine payments alone, the guide directs businesses to create a separate payment method configuration. (L13–22)
- The May 1, 2026 guide named `machine-payments@stripe.com` for deposit-mode access and required `2026-03-04.preview`. The November guide does not establish whether Dashboard approval alone grants deposit-mode access or whether the earlier email route remains available. (May guide, Before you begin and Create a PaymentIntent, November L13–30)

> [!warning] Contradiction
> The November guide requires `Stripe-Version: 2026-03-25.preview`, differing from the May guide’s `2026-03-04.preview`. Its lifecycle also says successful validation leads to `succeeded`, yet L110 says the PaymentIntent otherwise remains in `requires_action` after describing validation or matching failures. The guide does not explain when that final clause applies. (L30, L101–110)

- Create and confirm a `crypto` PaymentIntent with `mode=deposit` and select networks through `deposit_options.networks`. The November curl example uses USD and enables automatic payment methods. (L26–45)
- Show the customer the expected amount and currency from the PaymentIntent’s top-level `amount` and `currency` fields. For the selected network, take the deposit address and supported tokens from `next_action.crypto_display_details.deposit_addresses`. The guide lists network-specific USDC contracts at L133–139. (L50–95)
- After confirmation, `requires_action` appears as **Incomplete** in the Dashboard. Detection can take a few minutes after network confirmation. Stripe moves the PaymentIntent to `processing` during validation. Failed validation or an unmatched deposit returns it to `requires_payment_method`. (L101–110)
- After success, expand `latest_charge` and read `payment_method_details.crypto` on the charge for the transaction hash, buyer wallet address, network and token currency. (L114)
- Stripe cannot automatically match or return funds sent on the wrong network, with the wrong token contract, after expiration or for an inexact amount. Account for USD’s two decimal places and USDC’s six when calculating the transfer. (L120–123)
- Verify the sending wallet address before refunding. Stripe returns funds to that address, and customers who used an exchange or omnibus wallet might be unable to recover them. (L127–129)
- Sandboxes do not monitor crypto testnets. Use `simulate_crypto_deposit` with the helper reference query `?api-version=2026-03-25.preview`. The exact test hashes at L159–160 simulate success or charge failure with a return to `requires_payment_method` within 15 seconds. (L143–160)

See [[stripe-stablecoin-payments]].

- [[stripe]]

## Summary

API-only crypto payment flow returning deposit addresses per network. Customer sends stablecoins directly on-chain; Stripe auto-captures after settlement. Requires separate access request (machine-payments@stripe.com) and API version `2026-03-04.preview`.

## Key Details

**3 networks** (USDC only): Tempo, Base, Solana. US businesses only.

**Flow**: confirm PaymentIntent → `requires_action` (deposit addresses returned) → customer sends → `processing` → `succeeded`.

**Critical**: token amount must match exactly. USDC uses 6 decimal places vs USD's 2 (e.g., 1.01 USD = 1.010000 USDC). Any mismatch → cannot auto-match or return funds.

**Failure modes**: wrong network/token, funds after expiration, any amount mismatch.

**Refunds**: returned to original sending wallet. Warn if exchange/omnibus wallet.

**Testing**: `simulate_crypto_deposit` test helper; `testsuccess`/`testfailed` hash values.

**API**: `payment_method_types: ['crypto']`, `payment_method_options.crypto.mode: 'deposit'`, `deposit_options.networks: [...]`, `confirm: true`.

## Raw Sources

- [[raw/stripe-payments-deposit-mode-stablecoin-payments-2026-12-29|December 29, 2026 · Deposit mode stablecoin payments]]

- [[raw/stripe-payments-deposit-mode-stablecoin-payments-2026-11-07|payments/deposit-mode-stablecoin-payments · 2026-11-07]]

- [[stripe-crypto-deposit-mode-2025]] — verbatim webpage content (node block, JSON response, curl test helper, network support table)
