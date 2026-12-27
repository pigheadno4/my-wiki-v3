---
title: "Stripe — Working with SetupIntents, PaymentMethods, and BankAccounts in Treasury for platforms v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/working-with-bankaccount-objects"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-working-with-bankaccount-objects-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide described how legacy Treasury for platforms v1 integrations could save and verify US bank account details for inbound transfers, outbound transfers and outbound payments. Stripe warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L5–L16).

## Key takeaways and detail locators

- A reusable `PaymentMethod` could store US bank account credentials. For third-party outbound payments, the guide directed platforms to attach it to the `Customer` representing the external account owner. For inbound or outbound transfers involving an external account owned by the same business as the Stripe account, it directed attachment to the connected account or platform account (L13–L18).
- Previously collected Stripe `BankAccount` details could substitute for a `PaymentMethod` in those requests. Inbound transfers required `BankAccount.status=verified`. Stripe recommended `PaymentMethods` for the full feature set (L20).
- If a receiving bank notified Stripe of changed ACH account information for an associated account, Stripe automatically updated the corresponding `PaymentMethod` or `BankAccount` (L22).
- A `SetupIntent` saved credentials for the intended flows. `flow_directions` could specify `inbound`, `outbound` or both, and an existing payment method could become bidirectional. Account attachment used `attach_to_self=true`. Customer attachment used `customer` and required `attach_to_self` to be false or omitted (L26–L32).
- Debiting a US external bank account by inbound transfer required bank account verification and the account holder’s permission through a mandate associated with the payment method. Platforms had to offer connected accounts an opt-in and explain debit authorization, anticipated frequency and how amounts were determined. Sending money by outbound transfer or outbound payment required no mandate (L26, L36–L44).
- `POST /v1/setup_intents` required either an existing `payment_method` or inline `payment_method_data`. The guide specified a billing name for `us_bank_account`. Its commented example illustrated bidirectional flows, microdeposit verification, online mandate acceptance and `confirm=true` (L48–L59, L65–L81, L94–L110).
- The guide documented two setup outcomes. `succeeded` meant instant verification or no verification requirement, with no further action needed. `requires_action` directed the integrator to `next_action` to complete verification. The guide linked to separate verification instructions and did not describe failure handling (L28, L114–L119).
- After successful confirmation, Stripe emailed the connected account the mandate and collected bank account details. The default email referenced Stripe Payments. Platforms using Treasury without Stripe Payments could consider disabling Stripe emails and sending custom messages instead (L121).

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-working-with-bankaccount-objects-2026-11-07|treasury/connect/legacy/v1/moving-money/working-with-bankaccount-objects · 2026-11-07]]
