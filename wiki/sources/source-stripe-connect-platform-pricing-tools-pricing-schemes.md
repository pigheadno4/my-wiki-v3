---
title: "Connect platform pricing schemes"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-pricing-tools/pricing-schemes"
raw_files:
  - "stripe-connect-platform-pricing-tools-pricing-schemes-2026-12-29.md"
  - "stripe-connect-platform-pricing-tools-pricing-schemes-2026-11-07.md"
tags: [stripe, connect, pricing, application-fees]
---

## December 29, 2026 · Define a custom pricing strategy

Stripe applies the first matching rule in a platform’s enabled pricing scheme to each eligible payment, using the fallback fee if none matches. The December guide documents card wallet, invoice payment, invoice metadata and subscription metadata conditions.

- Configure up to 125 ordered rules in the Dashboard. A zero fallback leaves processing costs unrecovered on unmatched payments. Explicit `application_fee` or `transfer_data[amount]` values override scheme pricing. Account-specific overrides require the platform to pay Stripe fees and remain independent of default updates until reverted (Define a custom pricing strategy, December 29, 2026, lines 54–77). Standard Connect destination charges exclude individual overrides (Platform pricing tool, December 29, 2026, line 37).
- Each metadata condition can evaluate one key-value pair. If you configure multiple metadata key-value conditions, Stripe evaluates only the first condition. Update payment metadata through the API before capture. Dashboard payment metadata updates are ignored. Invoice metadata is fixed for pricing at invoice finalization. The guide specifies no separate subscription metadata cutoff.

On November 7, 2026, the condition table and metadata instructions covered payment metadata on PaymentIntents and Charges (lines 119–163). On December 29, 2026, the guide also lists card wallet type, invoice payment and invoice and subscription metadata, and specifies the invoice finalization cutoff (lines 110–154). The 125-rule limit and first-match behavior remain unchanged (November 7 line 31, December 29 line 30). The modifier example now shows 1.045 USD rounded to the same 1.05 USD result (November 7 line 172, December 29 line 163).

Evidence — [[raw/stripe-connect-platform-pricing-tools-pricing-schemes-2026-12-29|Define a custom pricing strategy, December 29]] · December 29, 2026 lines 9–45 for rule selection and activation, 54–77 for account overrides, 122 for wallet matching, 139–154 for invoice and metadata conditions, and 156–171 for modifiers and fee reconciliation. Platform pricing tool, December 29, 2026, line 37 covers the Standard Connect destination-charge exception.

Related December 29 guidance — [[source-stripe-connect-platform-pricing-tools#December 29, 2026 · Platform pricing tool|Platform pricing tool]]

Related — [[stripe]] · [[stripe-connect-platform-pricing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-platform-pricing-tools-pricing-schemes-2026-12-29|December 29, 2026 · Define a custom pricing strategy]]

- [[raw/stripe-connect-platform-pricing-tools-pricing-schemes-2026-11-07|Define a custom pricing strategy (2026-11-07)]]
