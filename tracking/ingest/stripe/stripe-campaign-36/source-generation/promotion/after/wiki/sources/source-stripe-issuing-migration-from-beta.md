---
title: "Stripe Issuing — Historical beta API migration ending March 1, 2021"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/migration-from-beta"
raw_files:
  - "stripe-issuing-migration-from-beta-2026-11-07.md"
tags: [stripe, issuing, api, migration]
---

## Overview

The November 7, 2026 capture preserves [[stripe|Stripe]]’s original US [[stripe-issuing#Overview|Issuing beta migration]] guide. Stripe announced March 1, 2021 as the beta API discontinuation date. The old and replacement API names described here belong to that transition period (raw lines 9–17).

## Transitional compatibility

During transition, old and replacement attributes exposed the same underlying value, and Stripe recommended reading either name. A renamed input accepted either name individually. New enum values could be written and read back, while existing records could still show an old enum. The Cardholder example lets a new object be created with either `business_entity` or `company` and reads back the value supplied. Stripe recommended writing the replacement enum and accepting either on reads during migration (raw lines 19–37).

## Authorization field migration

`amount` replaced `held_amount` as the aggregate authorized or denied amount in the cardholder currency. It did not zero at capture. The guide points to the sum of associated balance transaction amounts for the actual held amount. `currency` replaced `held_currency`, and `merchant_amount` and `merchant_currency` replaced `authorized_amount` and `authorized_currency`. The guide says reversals could reduce `merchant_amount`. The Approve endpoint’s renamed input was `amount` (raw lines 41–48).

The new synchronous-webhook-only `pending_request` nested the old `pending_held_amount`, `pending_authorized_amount` and `is_held_amount_controllable` as `amount`, `merchant_amount` and `is_amount_controllable`. Request history received the amount and currency renames and lost `violated_authorization_controls`. `authentication_failed`, `incorrect_cvc` and `incorrect_expiry` consolidated into `verification_failed`. `account_compliance_disabled` and `account_inactive` became `account_disabled`. The reasons and controls adopted `spending_controls`. `verification_data.three_d_secure` replaced the single authentication enum, with 3DS enrollment scope in the guide. The migration also renamed the postal code check and `wallet_provider`. See the later [[source-stripe-api-issuing-authorizations-object#Pending request and verification history|Authorization object reference]] (raw lines 49–67).

## Transaction, disputes, and settlement

The guide maps `cash_withdrawal` to `capture` and `refund_reversal` to `refund` with negative amount. It retires `dispute` and `dispute_loss` as Transaction types and removes the `dispute` list filter. It limits the `settlement` filter to Settlement feature users and adds `purchase_details`. The former second Transaction and its `issuing_transaction.created` event for won-dispute money movement give way to the Dispute’s own balance transactions and a distinct event (raw lines 69–79). See the later [[source-stripe-api-issuing-transactions-object#Capture, refund and reversal signs|Transaction reference]].

The guide renames the Dispute’s `disputed_transaction` to `transaction` and describes `issuing_dispute.funds_reinstated` carrying the updated Dispute and new BalanceTransaction after a win. It restricts `issuing_settlement.created` and `issuing_settlement.updated` to Settlement users. See the later [[source-stripe-api-issuing-disputes-object#Overview|Dispute object]] and [[source-stripe-api-issuing-disputes#Event triggers|event reference]] for the dated API contracts (raw lines 107–122).

## Cardholder, Card, and Balance

The migration removed Cardholder `is_default` and its list filter, required a Cardholder when creating a Card, replaced type `business_entity` with `company`, removed duplicate `billing.name` and renamed controls. See the later [[source-stripe-api-issuing-cardholders-object#Overview|Cardholder object]] (raw lines 81–86).

The guide represents former Card `lost` and `stolen` statuses as `canceled` with optional `cancellation_reason`. Replacement reasons moved from `loss`, `theft`, `damage` and `expiration` to `lost`, `stolen`, `damaged` and `expired`, and `replaced_by` was added. Card `name` gave way to `cardholder.name`. Shipping `speed` became `service` and `overnight` became `priority`. Updated spending controls removed `max_approvals`, `max_amount` and `currency`. The captured migration scopes `merchant_data.url` to 3DS enrollment and `pin` to PIN management, removes the Card list’s `source` and `name` inputs, and replaces Retrieve Details with `number` and `cvc` expansion on Retrieve. See the later [[source-stripe-api-issuing-cards-object#Overview|Card object]] (raw lines 88–105).

For the Balance object, the guide removes `issuing.pending` and directs readers to `issuing.available` (raw lines 124–126).

## Raw Sources

- [[raw/stripe-issuing-migration-from-beta-2026-11-07|November 7, 2026 capture]]
