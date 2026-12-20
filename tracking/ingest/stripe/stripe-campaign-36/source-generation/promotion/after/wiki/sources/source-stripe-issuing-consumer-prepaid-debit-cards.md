---
title: "Stripe Issuing — Consumer prepaid debit cards"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/consumer-prepaid-debit-cards"
raw_files:
  - "stripe-issuing-consumer-prepaid-debit-cards-2026-11-07.md"
tags: [stripe, issuing, consumer-prepaid, accounts-v2, money-management-v2]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] capture introduces consumer prepaid debit cards and points interested platforms to early-access sales. It describes a platform v2 FinancialAccount, each consumer’s connected account and Cardholder, and cards attached to the consumer’s v2 FinancialAccount. Platforms with access have the platform FinancialAccount created automatically, and its balance is separate from Payments. The guide describes rewards, disbursements, white-label cards, and existing-wallet use cases (raw lines 5–16, 18–58).

## Platform funding and consumer account setup

- Retrieve the platform FinancialAccount ID and create a US-bank FinancialAddress for funding credentials. The guide describes retrieving the routing and account numbers for external-bank funding, with availability potentially taking one business day depending on the source. The balance-read prose links the [[source-stripe-api-treasury-financial-accounts|v1 Treasury Financial Accounts reference]]. Its example uses a v2 Money Management FinancialAccount request (raw lines 50–99). For an ACH pull into the platform account, the guide’s example uses singular `/v2/money_management/inbound_transfer` and includes incomplete JSON (raw lines 420–446). The separate [[source-stripe-api-v2-money-management-inbound-transfers-create|Money Management v2 Inbound Transfer Create reference]] gives plural `/v2/money_management/inbound_transfers`. The captures leave that difference unresolved. See [[stripe-money-management-v2#Inbound Transfers]] for the broader API context.
- The consumer onboarding guide uses Accounts v2 and mentions projections for existing v1 Accounts. It calls the requested roles `storage`, `card_creator`, and `recipient` in prose. The Accounts v2 Create fixture calls the first configuration `storer`, and the later consumer FinancialAccount uses the distinct `storage` type. Record acceptance in Accounts v2 `attestations` and attach the default v1 Issuing Program with a connected-account `Stripe-Account` header (raw lines 130–308). See [[stripe-accounts-v2#Accounts and configurations]].
- Create the consumer FinancialAccount with `funds_usage_type=consumer` and connected-account `Stripe-Context`. The Close guide text says to pass all applied configurations, while its example lists `card_creator` and `recipient`. The guide directs platforms to account requirement webhooks and the linked verification references for exceptions (raw lines 310–352).

## Readiness, v1 issuance, and card funding

- KYC runs in the background. Early v1 Cardholder or Card creation can error before the relevant connected-account capability is active. The guide identifies `v2.core.account[configuration.card_creator].capability_status_updated` as the readiness event. It directs a retry after activation to use a new idempotency key because the v1 API caches the original error for at least 24 hours (raw lines 354–364).
- The dated examples create an individual Cardholder, create a Card with the consumer FinancialAccount in `financial_account_v2`, and separately activate the Card, whose default state is inactive. These v1 examples use the connected account’s `Stripe-Account` header. See [[stripe-issuing#Cardholders and cards]] and the generic [[source-stripe-api-issuing-cards-create|Card Create reference]] (raw lines 366–418).
- Fund the consumer FinancialAccount using [[stripe-money-management-v2#Outbound Payments|v2 Outbound Payments]] from the platform FinancialAccount, including before card issuance. Insufficient funds in the consumer account cause authorizations to decline. The guide illustrates v2 balance and transaction readback in the consumer’s `Stripe-Context` (raw lines 448–473, 491–510).
- The guide shows operation-specific preview pins. Examples include `2026-02-25.preview` for platform FinancialAccount List, `2026-03-25.preview` for Accounts v2 Create and Update and consumer transaction List, `2025-12-15.preview` for creating the consumer FinancialAccount, and `2026-01-28.preview` for Cardholder and Card operations and the Outbound Payment (raw lines 60–64, 140–144, 234–238, 314–324, 370–418, 454–458, 504–509).

## Card display and dispute notices

The capture links digital wallet manual and in-app provisioning separately from [[source-stripe-issuing-elements|Issuing Elements]] for presenting card information. Its v2 balance and transaction reads use the consumer account context. Follow the linked enriched merchant guide for a separate card-transaction presentation and counterparty topic (raw lines 475–510, 718–720).

The prepaid guide points to the Dashboard and API for submitting evidence and monitoring disputes. It describes platform-branded regulated emails sent by Stripe for this product and gives templates for receipt, managed-support evidence collection, provisional credit, resolution, and reversal. The findings text and deadlines are example template fields. See [[stripe-issuing#Disputes]] and [[source-stripe-issuing-consumer-compliance|the separate consumer program compliance guide]] for related operational duties (raw lines 512–716).

## Raw Sources

- [[raw/stripe-issuing-consumer-prepaid-debit-cards-2026-11-07|November 7, 2026 capture]]
