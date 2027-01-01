---
title: "Stripe — Find a Tax Association"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/tax/associations/find"
raw_files:
  - "stripe-api-tax-associations-find-2026-11-07.md"
tags: [stripe, api-v1, stripe-tax, tax-associations, payment-intents]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `GET /v1/tax/associations/find`. It requires a valid PaymentIntent ID in `payment_intent` and returns a Tax Association for [[stripe-tax|Stripe Tax]] (raw lines 5–7, 11–16 and 45–52).

The secret-key example uses `Stripe-Version: 2026-10-28.endive; payment_intent_with_tax_api_beta=v1`. Its response illustrates a calculation ID and two `committed` tax transaction attempts whose sources have `pi_` and `re_` prefixes. The `pi_` attempt source differs from the top-level PaymentIntent ID. This capture supplies no rule equating these IDs, missing-association response, or access eligibility for the illustrated beta header (raw lines 11–43 and 45–52).

- [[source-stripe-api-tax-associations-object#May 2025 preview Tax Association transaction attempts]] — 2025-05-28.preview reference. Preview Tax Association object replacement of status fields with tax_transaction_attempts.

- [[source-stripe-checkout-collect-taxes#November 2025 Clover automatic PaymentIntent tax commitment]] — 2025-11-17.clover reference. Dated integrated tax commitment at PaymentIntent capture and Tax Association announcement.

- [[source-stripe-api-tax-associations-object#November 2025 preview Tax Association transaction attempt presence]] — 2025-11-17.preview reference. Dated Tax Association response field presence independent of values and outcomes.

## Related Pages

- [[source-stripe-api-tax-associations-object]] — Association fields and attempt status.
- [[source-stripe-api-payment-intents-object]] — PaymentIntent object.
- [[source-stripe-checkout-collect-taxes#Record Transaction]] — Separate recording from a tax calculation.

## Raw Sources

- [[raw/stripe-api-tax-associations-find-2026-11-07|Find a Tax Association API, captured 2026-11-07]]
