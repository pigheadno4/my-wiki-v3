---
title: "Stripe Connect Transfers"
type: concept
category: technology
tags: [stripe, connect, transfers, transfer-reversals, api-v1]
---

## Overview

A Connect Transfer moves funds between Stripe accounts. Stripe separated the former use of Transfers from a Stripe account to a card or bank account into the Payout resource after the historical April 6, 2017 boundary. See [[source-stripe-api-transfers|Connect Transfers API]].

## Transfers

- The [[source-stripe-api-transfers-create#Transfer creation and funds availability|Create a Connect Transfer API]] describes an immediate transfer of pending balance when using a charge as `source_transaction`. Funds become available when the original charge becomes available.
- In the [[source-stripe-api-transfers-object|Connect Transfer Object]], `source_transaction` identifies the funding charge and is null for available-balance funding. `destination_payment` identifies the payment received by the destination Stripe account. A partial reversal can increase `amount_reversed` while `reversed` remains false.
- [[source-stripe-api-transfers-update|Update a Connect Transfer]] documents metadata editing. Description support remains unresolved because the overview names metadata alone and the parameter table also lists description.

- [[raw/stripe-api-transfers-list-2026-11-07]] — List Connect Transfers using the documented filters and group selector.

- [[raw/stripe-api-transfers-retrieve-2026-11-07]] — Transfers Retrieve endpoint.

- [[source-stripe-payment-intents#May 2026 Dahlia destination payment description and metadata|May 2026 Dahlia destination payment description and metadata]] — The May 2026 Dahlia release documents destination-payment description and metadata independently of the Transfer, with exact PaymentIntent and Charge scope.

- [[source-stripe-connect-account-balances#November 2026 Connect account balances|November 2026 Connect account balances]] — Consult the scope-specific Connect balance guide for explicit transfer retry, responsibility readback, external debits and reserves.

- [[raw/stripe-connect-2026-11-07]] — Dated Connect overview and integration entry points.

## Transfer Reversals

Connect transfer reversals add to the platform balance and subtract from the destination balance. The November family reference caps a destination-charge transfer reversal at the charge amount. A `transfer_group` reversal requires sufficient destination balance. See [[source-stripe-api-transfer-reversals]].

- [[source-stripe-api-transfer-reversals-create|November 2026 Create a Transfer Reversal API]] documents the remaining-amount cap, Stripe Account restriction on partial reversals, and optional proportional application fee refund.

- The List reference says the parent Transfer includes the ten most recent reversals by default. Use the dedicated [[source-stripe-api-transfer-reversals-list|List Transfer Reversals API]] for more history, with cursor pagination and a 1–100 page limit (default 10).

- The [[source-stripe-api-transfer-reversals-object|Transfer Reversal Object]] links the reversed Transfer and exposes distinct nullable, expandable destination payment refund, source refund, and balance transaction fields. The source refund identifies the refund responsible for the reversal.

- [[source-stripe-api-transfer-reversals-update|Update a Transfer Reversal]] documents metadata edits. Its overview mentions description, which the parameter table and request example leave unconfirmed.

- [[raw/stripe-api-transfer-reversals-retrieve-2026-11-07]] — Transfer Reversals Retrieve endpoint.

## Related routes

- [[source-stripe-terminal-connect#Separate charges and transfers]] — Terminal-specific Connect charge and transfer guidance.

- [[source-stripe-refunds]] — Charge refunds have their own state and refund API.

- [[source-stripe-api-transfers#August 2014 transfer balance-history change|August 2014 transfer balance-history change]] — Stripe removed `other_transfers`, `summary`, and `transactions` from automatic Transfer responses and centralized the balance information they had returned in `/v1/balance_transactions`. The legacy fields ceased to be available across all API versions on June 20, 2024.

- [[source-stripe-api-v2-money-management-received-credits-object#December 2025 preview connected-account Transfer reconciliation|December 2025 preview Received Credit reconciliation]] — Platform-side lookup for the linked Transfer ID when funds move from a connected account’s Stripe Balance to its platform’s Financial Account.

- [[source-stripe-api-accounts#August 2026 preview unsupported legacy Connect integration patterns|August 2026 preview unsupported legacy Connect integration patterns]] — In the August preview, new platforms setting up direct charges with legacy Express or Custom accounts may receive an API error. See the Dashboard exemption request.

- [[source-stripe-connect-account-debits#November 2026 Connect Account Debits|November 2026 Connect Account Debits]] — See the dated Account Debits guide for connected-account balance debits, consent, currency and reserve limits, directed corridors and paired Transfer/Payment records.
- [[source-stripe-connect-charges#November 2026 Connect charge types|November 2026 Connect charge types]] — Use the dated charge-type guide for direct, destination and separate funds flows, fee and settlement scope, refund funding and dispute recovery.
