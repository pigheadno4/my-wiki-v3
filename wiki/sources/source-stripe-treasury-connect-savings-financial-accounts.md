---
title: "Stripe — Savings financial accounts"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-treasury-for-platforms]
canonical_url: "https://docs.stripe.com/treasury/connect/savings-financial-accounts"
raw_files:
  - "stripe-treasury-connect-savings-financial-accounts-2026-12-29.md"
---

## December 29, 2026 · Savings financial accounts

Stripe’s December 29, 2026 Treasury for platforms guide describes how platforms can offer eligible UK Accounts v2 connected accounts one interest-bearing GBP savings financial account each. Platforms must request separate access and use API-based onboarding. The examples use `2026-12-16.preview`.

- Each connected account needs Treasury for platforms enabled and a storage financial account. Present Stripe’s business savings terms to its authorized representative and record acceptance. Stripe-hosted onboarding is unsupported. Verify that both inbound and outbound GBP `business_savings` capabilities under `money_manager` are active before attaching the savings account.
- Once the savings account is `open`, use `OutboundTransfer` only between that connected account’s storage and savings accounts. Savings accounts do not support Financial Addresses, Inbound Transfers, Outbound Payments, currency conversion, external payout methods or v1 balance-transfer APIs.
- Stripe posts the previous month’s realized interest as a read-only `EarnedCredit` on the second calendar day of each month. Reconcile succeeded interest credits by ID. Stripe provides no daily accrual data. Rates can rise or fall. On `v2.money_management.financial_account.updated`, retrieve the event with an `evt_rate` ID prefix, verify the change on the savings account and notify the connected account representative under the terms.
- In a sandbox, use the Earned Credit test helper and confirm both the success event and the posting within 24 hours.
- At closure, specify an open storage account belonging to the same connected account. Keep it open at least through the second calendar day of the following month so accrued interest can transfer successfully.

Evidence — [[raw/stripe-treasury-connect-savings-financial-accounts-2026-12-29|Savings financial accounts, December 29]] · December 29, 2026 capture. Access and eligibility L8–20, capability requests and status checks L22–58 and L87, terms acceptance L60–85, creation and retrieval L89–148, transfer restrictions and example L150–174, interest posting and ledger fields L176–216, rate updates L218–250, sandbox simulation L252–271, closure and forwarding L273–289.

## Related

[[stripe]] · [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-savings-financial-accounts-2026-12-29|December 29, 2026 · Savings financial accounts]]

