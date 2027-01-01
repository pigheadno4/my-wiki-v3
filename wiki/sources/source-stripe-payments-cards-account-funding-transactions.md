---
title: "Stripe — Account Funding Transactions (AFTs)"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-account-funding-transactions]
canonical_url: "https://docs.stripe.com/payments/cards/account-funding-transactions"
raw_files:
  - "stripe-payments-cards-account-funding-transactions-2026-12-29.md"
---

## December 29, 2026 · Account Funding Transactions (AFTs)

Stripe’s preview card integration guide explains how eligible businesses request Account Funding Transactions (AFTs) through server-side PaymentIntents. The card network can still process the payment as a standard purchase, so check the Charge to verify the outcome.

- Live processing requires Stripe approval and financial partner registration. Eligibility requirements include IC+ pricing, a dedicated Stripe account team and a supported MCC. Sandbox and test mode require no onboarding.
- Card networks require qualifying transfers to be identified as AFTs. Review amount and velocity limits and collect the sender and beneficiary fields required for the network and transaction type. Missing required data can lead to issuer declines. Businesses bear any fines, penalties or losses resulting from noncompliance.
- Visa bars US-based businesses from initiating cross-border AFTs to pull funds into the US. Non-US businesses can initiate cross-border pulls from US-issued cards. For cross-border Mastercard AFTs, the sender’s address or funding account must be within the acquirer’s area of use.
- Request `account_funding` for direct cryptocurrency purchases and wallet or exchange funding for later cryptocurrency purchases. Transactions involving a cryptocurrency purchase also require `digital_asset_category`.
- Multicapture, overcapture, incremental and extended authorization, and industry metadata for car rentals, flights and lodging produce `payment_intent_invalid_parameter` on AFTs. The error identifies the unsupported feature.

Evidence — [[raw/stripe-payments-cards-account-funding-transactions-2026-12-29|Account Funding Transactions (AFTs), December 29]] · December 29, 2026 capture, lines 9–43 for preview eligibility, network markets, compliance and live access, 45–101 for server-side creation, capture and Charge verification, 136–167 for cryptocurrency and unsupported features, 169–184 for test outcomes, and 186–248 for Visa and Mastercard domestic and cross-border requirements.

## Related

[[stripe]] · [[stripe-account-funding-transactions]]

## Raw Sources

- [[raw/stripe-payments-cards-account-funding-transactions-2026-12-29|December 29, 2026 · Account Funding Transactions (AFTs)]]

