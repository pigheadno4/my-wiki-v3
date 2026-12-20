---
title: "Connect platform pricing schemes"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-pricing-tools/pricing-schemes"
raw_files:
  - "stripe-connect-platform-pricing-tools-pricing-schemes-2026-11-07.md"
tags: [stripe, connect, pricing, application-fees]
---

## November 2026 Connect platform pricing schemes

The November 7, 2026 [[stripe|Stripe]] guide describes a Dashboard pricing scheme as up to 125 ordered rules. Stripe uses the first match for an eligible payment and the fallback otherwise. Fixed fees use an amount, variable fees use a rate with optional minimum and maximum, and blended fees add rate and fixed amount with an optional maximum. Stripe calculates the fee in its specified currency and converts it to settlement currency if needed. A zero fallback recoups no processing cost on unmatched payments. See [rules and fallback](../../raw/stripe-connect-platform-pricing-tools-pricing-schemes-2026-11-07.md#L9-L38).

### Activate and override pricing

**Save and enable** starts applying the change, **Schedule for later** sets a later date and time, and **Save and disable** saves without implementing it. Rollout time depends on connected-account count. The guide says a payment’s explicit `application_fee` or `transfer_data[amount]` overrides its scheme. Those are the guide’s terms. The [[source-stripe-connect-marketplace-tasks-app-fees#Destination charges|destination PaymentIntent example]] supplies the precise `application_fee_amount` field for that request.

Where the platform is the fee payer, create an individual override from a new scheme or a copy of default pricing. Later default updates do not affect the override. Choose **Revert to platform pricing** to resume the default. Default and override schemes have separate CSV exports. See [activation and override](../../raw/stripe-connect-platform-pricing-tools-pricing-schemes-2026-11-07.md#L40-L78) and [CSV export](../../raw/stripe-connect-platform-pricing-tools-pricing-schemes-2026-11-07.md#L80-L117).

### Rule inputs and fee reconciliation

The currency-conversion rule compares presentment against the connected-account settlement currency for direct and destination `on_behalf_of` charges, or platform settlement currency for other destination charges. The evaluation applies to charges and excludes transfers. Payment metadata may come from the PaymentIntent or Charge. Evaluate only the first metadata key-value condition and only metadata available before capture. Use API updates. The tool does not evaluate Dashboard metadata updates. See [rule condition table and metadata](../../raw/stripe-connect-platform-pricing-tools-pricing-schemes-2026-11-07.md#L119-L163).

Markups and discounts between 0% and 100% adjust the conditional or fallback fee and compound in scheme order. The Dashboard’s Collected Fees details show the matched rule, adjustments and historical scheme used for the fee. See [modifiers and fee details](../../raw/stripe-connect-platform-pricing-tools-pricing-schemes-2026-11-07.md#L165-L195). The calculation is illustrative and the guide shows no observed rollout or assessed fee.

## Related Pages

- [[source-stripe-connect-platform-pricing-tools#November 2026 Connect Platform Pricing Tool|Platform Pricing Tool prerequisites]]
- [[source-stripe-connect-marketplace-tasks-app-fees#Destination charges|Destination charge application fees]]
- [[source-stripe-connect-cost-passthrough#Network costs and other fees|Separate cost passthrough coverage]]

## Raw Sources

- [[raw/stripe-connect-platform-pricing-tools-pricing-schemes-2026-11-07|Define a custom pricing strategy (2026-11-07)]]
