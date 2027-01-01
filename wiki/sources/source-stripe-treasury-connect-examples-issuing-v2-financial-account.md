---
title: "Stripe — Integrate Treasury with Issuing"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-treasury-for-platforms]
canonical_url: "https://docs.stripe.com/treasury/connect/examples/issuing-v2-financial-account"
raw_files:
  - "stripe-treasury-connect-examples-issuing-v2-financial-account-2026-12-29.md"
---

## December 29, 2026 · Integrate Treasury with Issuing

This Treasury for platforms example shows how a Connect platform onboards a service provider to Issuing and creates employee expense cards funded by the provider’s v2 storage financial account. The GB sandbox example uses GBP and covers simulated funding, card activation, test authorizations and balance verification.

- Use a sandbox with Treasury for platforms access and its test keys throughout. The v2 account and money management examples use `2026-06-24.preview`. Issuing program listing uses `2026-06-24.preview` and matching uses `2026-12-16.preview`, both with `issuing_program_beta=v2`.
- Match the platform program in the connected account’s `Stripe-Context` with `is_default=true`. The response example shows `false`, leaving default status unresolved. The `card_creator` update confirms the request. Check money manager capability activation, fulfilled onboarding requirements and **Enabled** account status separately.
- Confirm the storage account is **Open**, simulate a credit through its financial address and verify available funds. Create the cardholder on the connected account. The sample cardholder is `active` but still lists past-due name requirements.
- Pass the storage account ID in `financial_account_v2` when creating the card. Physical cards require a shipping address. If status is omitted, activate the resulting `inactive` card before testing spending.
- The card response shows `livemode=true` despite the sandbox instructions. The test authorization shows `approved=true` and `status=reversed` with no transactions. Verify the test authorization and available balance separately. The example establishes neither capture nor the balance effect of a reversal.

Evidence — [[raw/stripe-treasury-connect-examples-issuing-v2-financial-account-2026-12-29|Integrate Treasury with Issuing, December 29]] · December 29, 2026 capture, lines 5–23 for Connect scope and sandbox access, 25–118 for account configurations and capabilities, 120–176 for Issuing program versions and matching, 178–192 for onboarding and activation checks, 194–240 for storage account status, 242–302 for simulated funding, 304–371 for cardholder ownership and requirements, 373–511 for card funding and activation, and 513–616 for authorization and balance verification.

## Related

[[stripe]] · [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-examples-issuing-v2-financial-account-2026-12-29|December 29, 2026 · Integrate Treasury with Issuing]]

