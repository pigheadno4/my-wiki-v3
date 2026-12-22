---
title: "Stripe — Blocked bank accounts"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/ach-direct-debit/blocked-bank-accounts"
raw_files:
  - "stripe-payments-ach-direct-debit-blocked-bank-accounts-2026-11-07.md"
tags: [stripe, ach-direct-debit]
---

## Overview

The November 7, 2026 guide explains how to diagnose ACH Direct Debit bank account blocks, monitor their removal and obtain the documentation needed to resolve suspected errors. It distinguishes the Payment Intents API’s second-dispute blocking threshold from immediate blocking for specified disputes on legacy Charges.

## Key takeaways and detail locators

- **Causes and prevention** (`## Reasons for blocked bank accounts`, `## Minimizing blocked customer bank accounts`). Nacha requires originators to review and confirm the account or take other action before reinitiating debits returned for reasons other than insufficient funds. Stripe blocks certain accounts until it can confirm resolution. Past insufficient-funds returns do not cause blocks. Stripe recommends Financial Connections Instant Verification, recognizable statement descriptors and providing Stripe Company IDs to banks that reject unfamiliar debits.
- **Confirmation failures** (`## Identifying blocked accounts`). The Dashboard labels affected ACH failures `blocked`. Blocked PaymentIntent and SetupIntent confirmations return HTTP 402 with `bank_account_unusable`. A PaymentIntent generates a failed Charge, while a SetupIntent creates a failed Setup Attempt.
- **Underlying reason** (`### Payment method status details`, `## Handling blocked bank accounts`). A secret-key request exposes `us_bank_account.status_details.blocked` on a blocked PaymentMethod. Its `network_code` is the raw ACH return code from a previous failed payment or dispute, and `reason` categorizes that code. The guide also directs Dashboard users to the failed PaymentIntent’s 402 event under **All activity** and its `last_payment_error.code`. Distinguish the general confirmation error from the specific block reason.
- **Monitoring and reuse** (`### Listening to status changes`, `### Payment method status details`). A blockable ACH return triggers `payment_method.automatically_updated` for all affected saved payment methods, including verified customer bank accounts created through the legacy ACH integration. Inspect the blocked field before future payments. Removal triggers equivalent events and clears the field across previously affected methods. Immediate reuse requires an active mandate or collection of a new one.
- **Suspected erroneous blocks** (`## Handling blocked bank accounts`). Confirm account validity and details with the customer first. Ask them to replace an inactive or invalid payment method. If the block appears erroneous, submit the applicable documentation to Stripe Support. Each of the following documents must show the full routing number, account number and account holder’s name. Stripe can unblock the account after confirming the information.
  - `bank_account_closed` requires a recent online banking screenshot or a bank letter confirming the account remains active.
  - `bank_account_frozen` and `bank_account_restricted` require a recent bank letter confirming debit capability or a bank statement showing recent debit activity.
  - `bank_account_invalid_details` requires a voided check or a recent online banking screenshot.
- **Unauthorized disputes** (`## Handling blocked bank accounts`). For `debit_not_authorized` or `bank_account_unusable`, contact the customer before attempting further debits. On Payment Intents, the first unauthorized dispute revokes the associated mandate and requires fresh customer authorization before another debit. A second disputed payment from that account triggers a block. For suspected accidental disputes, provide Support with written bank confirmation that the Stripe ACH ID is allowlisted, authorization restrictions are lifted and the customer has authorized future debits. Include account details such as the account number, routing number and holder’s name.
- **Deactivated tokenized numbers** (`## Handling blocked bank accounts`). For `tokenized_account_number_deactivated`, the customer must relink the account to update the payment method before resuming payments. No documentation is required.
- **Legacy Charges exception** (`## Optional: Legacy ACH Direct Debit with Charges`). A Charges API payment disputed for `debit_not_authorized` or `bank_account_unusable` immediately blocks the associated account. Stripe advises against using legacy ACH with Charges for new integrations and recommends migrating existing integrations to Payment Intents.

> [!warning] Contradiction
> The November 7 guide applies the second-dispute threshold in [[stripe-ach-direct-debit]] to Payment Intents. For legacy Charges, a dispute for `debit_not_authorized` or `bank_account_unusable` blocks the bank account immediately.

## Related

- [[stripe]]
- [[stripe-ach-direct-debit]]

## Raw Sources

- [[raw/stripe-payments-ach-direct-debit-blocked-bank-accounts-2026-11-07|payments/ach-direct-debit/blocked-bank-accounts · 2026-11-07]]
