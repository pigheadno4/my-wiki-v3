---
title: "Stripe Billing Proration Calculation Scripts"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/prorations"
raw_files:
  - "stripe-billing-scripts-prorations-2026-12-29.md"
  - "stripe-billing-scripts-prorations-2026-11-07.md"
tags: [stripe, billing, scripts, prorations, subscriptions]
---

## December 29, 2026 · Customize subscription prorations

Stripe Billing’s `billing.prorations` extension point lets you customize proration factors and displayed invoice line periods for subscription changes. The December 29, 2026 guide identifies `prorateItems` as private preview only and planned for deprecation.

- Configure the script account-wide. Only proration-event items are eligible, and one-off invoice items without complete service periods are excluded. Use `proration_behavior` to control creation timing.
- Return every input key with a factor and a dated period ending on the original service period’s end date. Divide the returned duration by `priceIntervalDuration` for positive debits or the corresponding debit’s service duration for negative credits. The maximum factor is 1,000. Extremely high absolute factors cause customers to be over-credited or over-debited. Test amounts in a sandbox before production. Script errors trigger standard functionality for the affected operation.

> [!warning] Contradiction
> The example output reverses the required signs for both input keys. The implementation note says Stripe ignores a wrong-sign factor, while validation says violations produce an error. Exact wrong-sign handling remains unresolved. The rounding example also retains the original period, so verify its factor against the duration rule.

November 7, 2026 offered early-access registration and described both script options (lines 9–21, 58–69). December 29, 2026 names `billing.prorations`, explains Dashboard field labels and explicitly warns that `prorateItems` is private preview only and planned for deprecation (lines 9–27). Account scope, creation controls and validation rules remain unchanged (November lines 89–92, 383–392 and December lines 39–42, 343–352). The rounding example moved unchanged, and best-practice field names now match the camelCase types (November lines 94–159, 400–406 and December lines 265–330, 367–373).

Evidence — [[raw/stripe-billing-scripts-prorations-2026-12-29|Customize subscription prorations, December 29]] · December 29, 2026 lines 9–42 for authoring, preview status and scope, 54–59 for calculation bases, 139–140, 174–175 and 246–255 for example signs, 289–328 and 339–374 for rounding, validation, testing and excessive-factor risk.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-billing-scripts-prorations-2026-12-29|December 29, 2026 · Customize subscription prorations]]

- [[raw/stripe-billing-scripts-prorations-2026-11-07|Stripe guide captured November 7, 2026]]
