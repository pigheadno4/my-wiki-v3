---
title: "Stripe — Tax Association object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/associations/object"
raw_files:
  - "stripe-changelog-clover-2025-11-17-tax-assocation-transaction-attempts-2026-11-07.md"
  - "stripe-changelog-basil-2025-05-28-flatten-tax-association-2026-11-07.md"
  - "stripe-api-tax-associations-object-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-associations, payment-intents]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] API reference defines `tax.association`. The `calculation` field identifies the [[source-stripe-api-tax-calculations-object|Tax Calculation]] included in the PaymentIntent. `payment_intent` identifies the [[source-stripe-api-payment-intents-object|PaymentIntent]] the association tracks. Nullable `tax_transaction_attempts` gives information about linked [[source-stripe-api-tax-transactions-object|Tax Transactions]] (raw lines 34–49).

The fixture shows two `committed` entries with transaction IDs, one with a `pi_` source and one with an `re_` source. The first source differs from the top-level PaymentIntent ID. The object leaves that example's ID relationship, the full attempt status set and payment or remittance outcomes unspecified. The [attempts query link](https://docs.stripe.com/api/tax/associations/object.md?query=tax_transaction_attempts) locates the nested schema (raw lines 9–32 and 42–49).

- [[source-stripe-checkout-collect-taxes#November 2025 Clover automatic PaymentIntent tax commitment]] — 2025-11-17.clover reference. Dated integrated tax commitment at PaymentIntent capture and Tax Association announcement.

### May 2025 preview Tax Association transaction attempts

In `2025-05-28.preview`, Stripe removed the Tax Association object’s top-level `status` and `status_details` fields and added `tax_transaction_attempts`. The changelog calls for upgrading integrations that read the removed fields and using the new attempts field. It leaves old-to-new status mappings and the attempt status set unspecified. The direct REST upgrade header was `Stripe-Version: 2025-05-28.preview`. (May raw lines 7–26 and 77–86.)

This is a change to the returned object. In the separately captured November [[source-stripe-api-tax-associations-find#Overview|Find reference]], the required input is `payment_intent`, with a Tax Association returned that illustrates `tax_transaction_attempts` (Find raw lines 9–52). The May capture also links a separate [PaymentIntent tax-calculation field rename](https://docs.stripe.com/changelog/basil/2025-05-28/rename-async-workflows) under Related changes (line 169).

- [[source-stripe-checkout-collect-taxes#May 2025 PaymentIntent tax linking preview migration]] — Same-date PaymentIntent tax linking preview request-field migration.

### November 2025 preview Tax Association transaction attempt presence

The November 17, 2025 preview says retrieved Tax Associations always return `tax_transaction_attempts`, which describes attempts to record tax transactions for the associated payment. The REST row changes the returned property from optional to required. This is a field-presence guarantee for the named preview. It gives no fixture or rule for null versus an empty list, the number or states of attempts, or whether any transaction committed successfully. The later object reference above describes the field as nullable, a distinct property from presence. (November changelog lines 9–23.)

Ruby, Python, PHP and Node.js also list the optional-to-required change. Java, Go and .NET are marked unaffected in the SDK change tables. The direct REST upgrade uses `Stripe-Version: 2025-11-17.preview`. See [[source-stripe-api-tax-associations-find#Overview|Find Tax Association]] for the separately documented lookup input and [[source-stripe-checkout-collect-taxes#November 2025 Clover automatic PaymentIntent tax commitment|Clover PaymentIntent tax commitment]] for the separately scoped integration flow. (Lines 25–70.)

## Related Pages

- [[source-stripe-api-tax-associations-find]] — Find an association using a PaymentIntent ID.
- [[stripe-tax#Payment Intents: Full Tax API]] — Stripe Tax integration context.
- [[source-stripe-checkout-collect-taxes#Record Transaction]] — Separate explicit transaction recording workflow.

- [[raw/stripe-api-tax-associations-2026-11-07]] — Tax Associations family map. Find is a separately documented endpoint.

## Raw Sources

- [[raw/stripe-changelog-clover-2025-11-17-tax-assocation-transaction-attempts-2026-11-07|November 17, 2025 preview Tax Association transaction attempt presence changelog]]
- [[raw/stripe-changelog-basil-2025-05-28-flatten-tax-association-2026-11-07|May 28, 2025 Tax Association transaction attempts preview changelog]]
- [[raw/stripe-api-tax-associations-object-2026-11-07|Tax Association object API, captured 2026-11-07]]
