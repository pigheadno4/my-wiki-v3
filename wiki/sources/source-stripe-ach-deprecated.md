---
title: "Stripe — Deprecated ACH Direct Debit with Charges"
type: source
date_ingested: 2026-11-29
date_updated: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/ach-deprecated"
raw_files:
  - "stripe-api-customer-bank-accounts-2026-11-07.md"
  - "stripe-ach-deprecated-2026-11-07.md"
tags: [stripe, ach, charges, legacy, connect]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] capture documents the historical Charges API workflow for [[stripe-ach-direct-debit|ACH Direct Debit]]. The guide is deprecated and blocks new users from onboarding to this API. It recommends Payment Intents migration for existing Charges users. The separate [[source-stripe-ach-migration|migration guide]] says integrations still creating legacy ACH payments must move to Payment Intents or Checkout Sessions (migration raw lines 9–11).

## Legacy collection and charge flow

Use USD and US customer bank accounts. The merchant also needs a US USD bank account. Collect bank and routing details and the account holder’s name and ownership type. Verify the account and obtain authorization from the customer before debiting it. The guide describes Plaid instant verification or Stripe.js collection with two microdeposits. The manual path has a three-failed-attempt limit. An unverified account causes a charge error. The legacy charge can use a verified bank account on a Customer. When a Customer has multiple stored sources, supply the intended bank account as `source` (raw lines 25–39 and 159–207).

A newly created charge and its net Balance Transaction start pending. The charge can transition to succeeded or failed after bank acknowledgment, and failure reverses the pending balance entry. The guide describes acknowledgment taking up to five business days and successful funds appearing in the available Stripe balance after seven business days. Its webhook section says `charge.succeeded` is sent after success and funds availability. The separate migration guide’s comparison instead lists legacy settlement as T+6 (migration raw line 22). The captures do not reconcile the timing descriptions (raw lines 227–247 and 265–273).

## Disputes and refunds

A bank can still send a failure after a charge has succeeded. The guide describes a dispute and failure fee in that case. Stripe removes funds if the bank accepts a return request, and the merchant cannot contest an ACH reversal through Stripe. Bank dispute windows are generally up to 60 calendar days for personal accounts and two business days for business accounts, with rare exceptions. A merchant refund and a bank dispute can both credit the customer.

The legacy guide describes requesting an ACH refund within 90 days. Notify the customer immediately when issuing it and say funds may take two to five business days to appear. It documents `refund.failed` if the refund cannot be processed and tells the merchant to return funds outside Stripe in that case (raw lines 241–263).

## Detail locators

- Plaid client/server exchange and environment examples appear at raw lines 41–157. Manual verification, authorization and test examples appear at raw lines 159–225.
- Raw lines 265–273 cover Charge and bank source notifications. The historical Connect example distinguishes direct charges on the connected account and destination charges on the platform (raw lines 275–290).

## Customer Bank Accounts API overview

The separate [2026-11-07 Customer Bank Accounts API family](https://docs.stripe.com/api/customer_bank_accounts) describes bank accounts used as payment methods on `Customer` objects. Connected-account External Accounts are transfer destinations on `Account` objects and can be bank accounts or debit cards. Keep the two object scopes distinct even when both are described as bank accounts (API family lines 53–57).

| Customer operation | Route |
| --- | --- |
| [Create](https://docs.stripe.com/api/customer_bank_accounts/create.md) | `POST /v1/customers/:customer_id/sources` |
| [Update](https://docs.stripe.com/api/customer_bank_accounts/update.md) | `POST /v1/customers/:customer_id/sources/:bank_account_id` |
| [Retrieve](https://docs.stripe.com/api/customer_bank_accounts/retrieve.md) | `GET /v1/customers/:customer_id/bank_accounts/:bank_account_id` |
| [List](https://docs.stripe.com/api/customer_bank_accounts/list.md) | `GET /v1/customers/:customer_id/bank_accounts` |
| [Delete](https://docs.stripe.com/api/customer_bank_accounts/delete.md) | `DELETE /v1/customers/:customer_id/sources/:bank_account_id` |
| [Verify](https://docs.stripe.com/api/customer_bank_accounts/verify.md) | `POST /v1/customers/:customer_id/sources/:bank_account_id/verify` |

The family gives endpoint navigation at lines 7–31. It lists `customer.source.created`, `customer.source.deleted`, and `customer.source.updated` for Customer sources and the separate `account.external_account.created`, `account.external_account.deleted`, and `account.external_account.updated` group for external accounts (API family lines 33–51). Follow the individual operation references for parameter and result details.

- [[source-stripe-api-customer-bank-accounts-object]] — Customer Bank Account object response and statuses.

- [[source-stripe-legacy-apis#Update a Customer's legacy bank account]] — Customer-owned legacy bank account updates.

## Related

- [[source-stripe-ach-direct-debit]] and [[source-stripe-ach-migration]] describe newer integration paths.
- [[source-stripe-legacy-apis]] covers related older API guidance.

## Raw Sources

- [[raw/stripe-api-customer-bank-accounts-2026-11-07|2026-11-07 Customer Bank Accounts API family]]
- [[raw/stripe-ach-deprecated-2026-11-07|Stripe legacy ACH with Charges guide, captured November 7, 2026]]
