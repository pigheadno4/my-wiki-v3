---
title: "Stripe Billing Proration Calculation Scripts"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/prorations"
raw_files:
  - "stripe-billing-scripts-prorations-2026-11-07.md"
tags: [stripe, billing, scripts, prorations, subscriptions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide provides an early-access request for the [[stripe-billing-scripts|Prorations extension]]. It customizes the factor and displayed line-item period for items from proration events. It is account-level, excludes one-off invoice items without a complete service period, and leaves creation timing to `proration_behavior` (raw lines 7–29, 75–92 and 329–349).

## Factor calculation and validation

Implement `prorateItems` and return an entry for each input key with `prorationFactor` and `lineItemPeriod`, including start and end dates. A debit uses the full `priceIntervalDuration` as its basis and a positive factor. A credit uses the period of the corresponding debit as its basis and a negative factor. The returned period must end on the original service period's end date. The guide states a maximum factor value of 1,000 and requires the factor to match the returned period duration divided by the applicable basis, with the appropriate sign (raw lines 39–56, 172–242 and 383–392).

## Example and fallback qualifications

> [!warning] Contradiction
> The output fixture gives a positive factor to the input credit key and a negative factor to the input debit key (raw lines 246–327 and 351–373). The sign rules say the reverse. The implementation note says Stripe ignores the offending factor, while the validation section says violations produce a validation error (raw lines 165–169 and 383–392). The capture leaves the exact wrong-sign handling unresolved.

The TypeScript input marks `correspondingDebit` optional, while the sample's credit branch accesses it with a non-null assertion. The rounding example changes the factor while returning the original service period, so check it against the written duration-ratio requirement. The general script warning says invalid results, exceptions and timeouts fall back to standard functionality for the affected operation. Test in a sandbox before using the script in production (raw lines 31–37, 111–158, 211–228 and 376–402).

## Related Pages

- [[stripe-billing-scripts]] — Typed Billing extensions.
- [[stripe-subscriptions-prorations]] — General proration triggers and creation controls.
- [[source-stripe-subscriptions-prorations]] — Standard Subscription proration guide.
- [[source-stripe-billing-scripts-stripe-authored-proration]] — Prebuilt proration scripts.

## Raw Sources

- [[raw/stripe-billing-scripts-prorations-2026-11-07|Stripe guide captured November 7, 2026]]
