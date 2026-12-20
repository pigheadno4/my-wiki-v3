---
title: "Testing Connect platform pricing schemes"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-pricing-tools/testing"
raw_files:
  - "stripe-connect-platform-pricing-tools-testing-2026-11-07.md"
tags: [stripe, connect, pricing, testing]
---

## November 2026 testing Connect platform pricing schemes

The November 7, 2026 [[stripe|Stripe]] guide describes two ways to test application-fee pricing before enabling it for live accounts.

- **Sandbox.** Construct payments for test businesses that match supported conditions without charging real connected accounts. Each new sandbox copies live pricing configuration into a separate test instance and assigns all groups to the default scheme. See [sandbox setup and group reset](../../raw/stripe-connect-platform-pricing-tools-testing-2026-11-07.md#L9-L15).
- **Historical comparison.** From the pricing scheme’s Dashboard menu choose **Test**, add up to 50 historical charge IDs, select charges and run the comparison. The charge must be one for which the platform paid Stripe’s fees. Testing a charge without that fee payer fails. Results show transaction amount, original and recalculated application fees, the original matched rule if a scheme computed the original fee, and the recalculated matched rule. See [simulation inputs, output and failure](../../raw/stripe-connect-platform-pricing-tools-testing-2026-11-07.md#L17-L37).

A test compares fees without submitting a pricing update. Submit live changes separately from the scheme page. The guide gives no exact failure code or observed simulation or fee result.

## Related Pages

- [[source-stripe-connect-platform-pricing-tools#November 2026 Connect Platform Pricing Tool|Actual payment pricing eligibility]]
- [[source-stripe-api-application-fees#Endpoints and events|Application Fees operations and events]]
- [[source-stripe-connect-cost-passthrough#Network costs and other fees|Separate cost passthrough coverage]]

## Raw Sources

- [[raw/stripe-connect-platform-pricing-tools-testing-2026-11-07|Test pricing schemes (2026-11-07)]]
