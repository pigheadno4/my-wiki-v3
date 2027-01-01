---
title: "Stripe Connect Transfers"
type: concept
category: technology
tags: [stripe, connect, transfers, transfer-reversals, api-v1]
---

## Overview

A Connect Transfer moves funds between Stripe accounts. Stripe separated the former use of Transfers from a Stripe account to a card or bank account into the Payout resource after the historical April 6, 2017 boundary. See [[source-stripe-api-transfers|Connect Transfers API]].

- [[raw/stripe-connect-legacy-add-and-pay-out-guide-2026-11-07]] — Exact deprecated Connect fund and payout flow guide.

## Transfers

- The [[source-stripe-api-transfers-create#Transfer creation and funds availability|Create a Connect Transfer API]] describes an immediate transfer of pending balance when using a charge as `source_transaction`. Funds become available when the original charge becomes available.
- In the [[source-stripe-api-transfers-object|Connect Transfer Object]], `source_transaction` identifies the funding charge and is null for available-balance funding. `destination_payment` identifies the payment received by the destination Stripe account. A partial reversal can increase `amount_reversed` while `reversed` remains false.
- [[source-stripe-api-transfers-update|Update a Connect Transfer]] documents metadata editing. Description support remains unresolved because the overview names metadata alone and the parameter table also lists description.

- [[raw/stripe-api-transfers-list-2026-11-07]] — List Connect Transfers using the documented filters and group selector.

- [[raw/stripe-api-transfers-retrieve-2026-11-07]] — Transfers Retrieve endpoint.

- [[source-stripe-payment-intents#May 2026 Dahlia destination payment description and metadata|May 2026 Dahlia destination payment description and metadata]] — The May 2026 Dahlia release documents destination-payment description and metadata independently of the Transfer, with exact PaymentIntent and Charge scope.

- [[source-stripe-connect-account-balances#November 2026 Connect account balances|November 2026 Connect account balances]] — Consult the scope-specific Connect balance guide for explicit transfer retry, responsibility readback, external debits and reserves.

- [[raw/stripe-connect-2026-11-07]] — Dated Connect overview and integration entry points.

- [[source-stripe-connect-funds-segregation#Capture and transfer|Funds segregation]] — November 2026 private-preview allocation, settlement and charge-linked transfers.
- [[source-stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers#November 2026 Marketplace separate charges and transfers|Marketplace separate charges and transfers]] — Hosted Checkout, transfer groups, charge funding and cross-border balance scope.

- [[source-stripe-connect-funds-segregation#November 2026 Connect funds segregation]] — Dated Connect funds segregation and allocated payment movement.

- [[source-stripe-connect-stablecoin-payouts#November 2026 Connect stablecoin payouts]] — Connect stablecoin payout availability, prerequisites and destination scope.

## Transfer Reversals

Connect transfer reversals add to the platform balance and subtract from the destination balance. The November family reference caps a destination-charge transfer reversal at the charge amount. A `transfer_group` reversal requires sufficient destination balance. See [[source-stripe-api-transfer-reversals]].

- [[source-stripe-api-transfer-reversals-create|November 2026 Create a Transfer Reversal API]] documents the remaining-amount cap, Stripe Account restriction on partial reversals, and optional proportional application fee refund.

- The List reference says the parent Transfer includes the ten most recent reversals by default. Use the dedicated [[source-stripe-api-transfer-reversals-list|List Transfer Reversals API]] for more history, with cursor pagination and a 1–100 page limit (default 10).

- The [[source-stripe-api-transfer-reversals-object|Transfer Reversal Object]] links the reversed Transfer and exposes distinct nullable, expandable destination payment refund, source refund, and balance transaction fields. The source refund identifies the refund responsible for the reversal.

- [[source-stripe-api-transfer-reversals-update|Update a Transfer Reversal]] documents metadata edits. Its overview mentions description, which the parameter table and request example leave unconfirmed.

- [[raw/stripe-api-transfer-reversals-retrieve-2026-11-07]] — Transfer Reversals Retrieve endpoint.

- [[source-stripe-connect-disputes#Transfer reversal timing and destination workflows]] — November 2026 dispute-related recovery timing, balance failure paths and destination workflow overlap.
- [[source-stripe-connect-funds-segregation#Refunds, disputes and reversals|Reversing allocated transfers]] — Preview refund and dispute funding order and restoration to the original allocation.
- [[source-stripe-connect-marketplace-tasks-refunds-disputes#November 2026 Marketplace refunds and disputes|Marketplace refunds and disputes]] — Reversal timing for accepted or challenged disputes, proportional refunds and recovery limits.

- [[source-stripe-connect-disputes#November 2026 Connect payment disputes]] — Dated direct and indirect dispute, fee and reversal responsibilities.

- [[source-stripe-connect-funds-segregation#November 2026 Connect funds segregation]] — Dated Connect funds segregation and allocated payment movement.

## Related routes

- [[source-stripe-transfer-payout-split]] — API version `2017-04-06` migration guide covering the Transfer and Payout split, field and event changes, balance transaction types, Account renames and legacy Recipients access.

- [[source-stripe-terminal-connect#Separate charges and transfers]] — Terminal-specific Connect charge and transfer guidance.

- [[source-stripe-refunds]] — Charge refunds have their own state and refund API.

- [[source-stripe-api-transfers#August 2014 transfer balance-history change|August 2014 transfer balance-history change]] — Stripe removed `other_transfers`, `summary`, and `transactions` from automatic Transfer responses and centralized the balance information they had returned in `/v1/balance_transactions`. The legacy fields ceased to be available across all API versions on June 20, 2024.

- [[source-stripe-api-v2-money-management-received-credits-object#December 2025 preview connected-account Transfer reconciliation|December 2025 preview Received Credit reconciliation]] — Platform-side lookup for the linked Transfer ID when funds move from a connected account’s Stripe Balance to its platform’s Financial Account.

- [[source-stripe-api-accounts#August 2026 preview unsupported legacy Connect integration patterns|August 2026 preview unsupported legacy Connect integration patterns]] — In the August preview, new platforms setting up direct charges with legacy Express or Custom accounts may receive an API error. See the Dashboard exemption request.

- [[source-stripe-connect-account-debits#November 2026 Connect Account Debits|November 2026 Connect Account Debits]] — See the dated Account Debits guide for connected-account balance debits, consent, currency and reserve limits, directed corridors and paired Transfer/Payment records.
- [[source-stripe-connect-charges#November 2026 Connect charge types|November 2026 Connect charge types]] — Use the dated charge-type guide for direct, destination and separate funds flows, fee and settlement scope, refund funding and dispute recovery.

- [[source-stripe-connect-charges#November 2026 supported Connect configuration migration]] — Dated Connect guide for switching to direct charges or re-onboarding under a new account configuration.
- [[source-stripe-connect-charges#November 2026 Connect cross-border payouts]] — Dated product-specific geography, supported funds flows and recipient agreement boundary.
- [[source-stripe-connect-currencies-fx-quotes-api#Quote scope by charge type]] — November 2026 Connect guide for the separate-charge and standalone Transfer FX quote paths.
- [[source-stripe-connect-design-an-integration#Charges, payouts and managed risk]] — November 2026 Accounts v1 design guide for charge type, platform funding, payout and risk choices.
- [[source-stripe-connect-marketplace-quickstart#November 2026 Connect Marketplace quickstart|Marketplace quickstart]] — Recipient onboarding, seller-linked platform catalog and hosted destination Checkout examples.
- [[source-stripe-connect-network-cost-passthrough-platforms#Manage the pricing scheme|Connect network cost passthrough]] — IC++ eligibility, scheduled pricing schemes and recovery transfers.

- [[source-stripe-connect-currencies-fx-quotes-api#November 2026 Connect FX Quotes]] — Dated Connect FX Quotes account modes and transfer integration.

- [[source-stripe-connect-design-an-integration#November 2026 Connect integration design]] — Dated Connect integration design and responsibility choices.

- [[source-stripe-connect-network-cost-passthrough-platforms#November 2026 Connect network cost passthrough]] — Dated platform network cost reporting and fee scope.

## December 2026 documentation

- [[source-stripe-connect-charges#December 29, 2026 · Connect cross-border payouts|Connect cross-border payouts]] — December 2026 Stripe Connect guide to cross-border payouts through `v1 Transfers`, eligible countries, service agreements and supported funds flows.

- [[source-stripe-connect-marketplace-quickstart#December 29, 2026 · Marketplace quickstart|Marketplace quickstart]] — December 2026 Connect marketplace quickstart for recipient onboarding, a platform catalog and hosted Checkout destination routing with one-time and subscription fee examples.

- [[source-stripe-connect-design-an-integration#December 29, 2026 · Design an advanced Connect integration using the Accounts v1 API|Design an advanced Connect integration using the Accounts v1 API]] — Accounts v1 Connect design guide for onboarding, Dashboard access, regional charge restrictions and negative balance responsibility.
- [[source-stripe-connect-marketplace-tasks-refunds-disputes#December 29, 2026 · Handle refunds and disputes|Handle refunds and disputes]] — Stripe Connect marketplace guide to indirect-charge refunds, negative balances and dispute reversal timing.
- [[source-stripe-data-query-transactions#December 29, 2026 · Query transactional data|Query transactional data]] — Stripe transactional reporting guide covering partial capture across `2025-03-31.basil`, automatic payout reconciliation and Connect transfers.
- [[source-stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers#December 29, 2026 · Accept a payment using separate charges and transfers|Accept a payment using separate charges and transfers]] — December 2026 Stripe Connect marketplace guide to customer payments through Stripe-hosted Checkout, platform-owned charges, separate transfer creation and execution, funds segregation and regional limits.
- [[source-stripe-connect-funds-segregation#December 29, 2026 · Funds segregation for separate charges and transfers|Funds segregation for separate charges and transfers]] — Stripe Connect private-preview guide to segregating separate charges, transferring allocated funds and recovering reversed funds after a lost dispute.
- [[source-stripe-connect-account-debits#December 29, 2026 · Debit connected accounts|Debit connected accounts]] — December 2026 Stripe Connect guide to debiting connected account balances, domestic eligibility and directed cross-border corridors.
