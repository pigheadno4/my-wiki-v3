---
title: "Stripe Global Payouts"
type: concept
category: technology
tags: [stripe, stripe-global-payouts]
---

## Overview

Stripe Global Payouts lets a sender use a financial account to pay a recipient by USD paper check in the documented private preview. See [[source-stripe-global-payouts-send-money-paper-checks#December 29, 2026 · Send payouts by paper check|Send payouts by paper check]].

Stripe Global Payouts lets senders fund domestic and cross-border payouts from a balance using payment rails that vary by destination. See [[source-stripe-global-payouts-supplemental-pricing-information#December 29, 2026 · Supplemental pricing information|Supplemental pricing information]].

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-global-payouts-sepa-instant-network-support#December 29, 2026 · Adds SEPA Instant network support for Global Payouts|Adds SEPA Instant network support for Global Payouts]] — Stripe `2026-12-16.endive` release note on configuring SEPA Instant for eligible EU recipients and selecting it on Global Payouts `OutboundPayment` and `PayoutIntent` requests.

- [[source-stripe-changelog-endive-2026-10-28-global-payouts-capabilities-accounts-api-v2#December 29, 2026 · Adds support for Global Payouts capabilities in the Accounts v2 API|Adds support for Global Payouts capabilities in the Accounts v2 API]] — Stripe’s `2026-10-28.endive` release note covers Accounts v2 recipient capabilities and migration to per-currency payout defaults for Global Payouts.
- [[source-stripe-changelog-endive-2026-11-18-apple-pay-global-payouts#December 29, 2026 · Adds Apple Pay as a supported payout method for Global Payouts|Adds Apple Pay as a supported payout method for Global Payouts]] — Stripe `2026-11-18.preview` release note on registering Apple Pay for Global Payouts and using the Payout Method ID in a Payout Intent.

- [[source-stripe-accounts-v2-use-accounts-as-customers#December 29, 2026 · Reuse payment credentials for Global Payouts|Reuse payment credentials for Global Payouts]] — December 29, 2026 Global Payouts guide to reusing Accounts v2 customer credentials, enabling payout methods and handling detachment under the preview API.

- [[source-stripe-global-payouts-testing#December 29, 2026 · Test payouts|Test payouts]] — Use Stripe’s December 2026 Global Payouts sandbox guide to test recipient verification and payout outcomes after enabling payouts and funding the sandbox financial account.

- [[source-stripe-global-payouts-supplemental-pricing-information#December 29, 2026 · Supplemental pricing information|Supplemental pricing information]] — Use Stripe’s December 2026 Global Payouts guide to check cross-border fees by destination and rail, including Canada EFT at 0.50 CAD.

- [[source-stripe-global-payouts-send-money-paper-checks#December 29, 2026 · Send payouts by paper check|Send payouts by paper check]] — December 2026 private preview guide for sending USD paper checks through `PayoutIntent` or `OutboundPayment` after both accounts’ paper check capabilities become `active`.
