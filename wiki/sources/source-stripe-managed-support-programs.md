---
title: "Stripe — Managed Support programs"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-managed-support]
canonical_url: "https://docs.stripe.com/managed-support/programs"
raw_files:
  - "stripe-managed-support-programs-2026-12-29.md"
---

## December 29, 2026 · Managed Support programs

Stripe’s Managed Support guide defines coverage, phone authentication and handoffs for consumer credit and debit cards, stablecoin-backed cards and Treasury consumer wallets. Platforms must match customer-facing identifiers and dispute routing to their program and agreed support scope.

- Display the card’s last four digits for card programs or the account’s last four digits alongside the Treasury wallet support number. Debit programs with a wallet must also display `account_last4`. Agents can’t bypass required authentication, including additional verification and multi-factor authentication for higher-risk actions.
- Confirm credit workflows and approval rules before publishing them. Don’t assume agents can approve credit-limit increases. Confirm the correct process with Stripe before applying debit Regulation E procedures to credit disputes. Existing credit programs migrating to Stripe must complete the agreed bank-account validation risk assessment if agents take phone payments.
- For unbranded stablecoin-backed cards, display Stripe’s approved shared support number in the card interface and help content. Agree on responsibility for platform-owned wallets, ledgers and money movement before launch. Route potentially regulated disputes and complaints to Stripe without deciding eligibility solely from the customer’s wording.
- Treasury marketplace consumer wallets receive a dedicated platform number even under unbranded support. Wallet dispute API intake is unavailable. Direct customers to the Managed Support phone line and retain an existing support channel for out-of-scope inquiries. Customers can submit relevant evidence through the agreed process.

Evidence — [[raw/stripe-managed-support-programs-2026-12-29|Managed Support programs, December 29]] · Authentication factors, lines 11–21. Consumer credit and debit cards, lines 23–64, including credit approval limits and dispute rules at lines 31–46 and migration requirements at lines 60–64. Stablecoin-backed cards, lines 66–82. Treasury consumer wallets, lines 84–109, including routing examples at lines 92–101 and phone routing, API limitations and customer evidence submission at line 107.

## Related

[[stripe]] · [[stripe-managed-support]]

## Raw Sources

- [[raw/stripe-managed-support-programs-2026-12-29|December 29, 2026 · Managed Support programs]]

