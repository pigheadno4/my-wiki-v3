---
title: "November 2026 Connect Platform Growth Studio"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/dashboard/grow-your-connect-business"
raw_files:
  - "stripe-connect-dashboard-grow-your-connect-business-2026-11-07.md"
tags: [stripe, connect, platform-growth, campaigns, pricing, preview]
---

## November 2026 Connect Platform Growth Studio

The November 7, 2026 [[stripe|Stripe]] guide describes two Dashboard tools in the Platform Growth Studio private preview. Access requires the platform to pay Stripe fees, expressed as `defaults.responsibilities.fees_collector=application` in Accounts v2 or `controller.fees.payer=application` in Accounts v1. Campaigns also require the Platform pricing tool. The access form is a request for the preview (raw lines 9–32).

### Recommendations

Stripe says it analyzes the previous month's payment activity in the first week of each calendar month, generating recommendations for expansion, pricing and integration. Expansion uses adoption and estimated margin impact by country. Pricing identifies low or negative margin segments and can show a peer take-rate benchmark. Some pricing recommendations allow simulation using historical volume, without changing active schemes. Integration recommendations can identify application fee retention or transfer reversal opportunities around refunds and disputes (raw lines 34–107).

### Campaign eligibility and lifecycle

Campaigns offer time-limited promotional pricing for payment methods or Instant Payouts. Connected accounts must be valid, managed by the platform, have Stripe fees paid by the platform, and have no overlapping campaign. For the payment method, Stripe must be able to enable it in that country without adding requirements. New-method campaigns target one configuration and permit `off_by_default` methods while excluding blocked or already enabled ones. Current-method campaigns use methods already enabled in the selected configuration. The campaign start must be at least four hours ahead (raw lines 109–138).

Select Stripe's recommended account group or upload a CSV of v1 or v2 account IDs. Each included payment method needs a promotional pricing rule. Promotional pricing takes precedence over applicable conditional or fallback rules, while fee modifiers and additional fees still apply. Scheduling validates account eligibility and provides a results CSV with `enrolled` or an ineligibility reason. Scheduled configuration is fixed. Canceling before start has no effect; canceling an active campaign removes promotional pricing immediately. Normal completion also ends promotional pricing. Methods newly enabled at campaign start remain enabled after completion or active cancellation. The guide provides no specific admission, enrollment or realized lift (raw lines 129–166).

## Related Pages

- [[source-stripe-payment-method-rules#Connect availability rules and method configurations]] — Related configuration and inheritance scope.
- [Connect Margin Reports](https://docs.stripe.com/connect/margin-reports.md) — Separate reporting guide.
- [Platform pricing tool](https://docs.stripe.com/connect/platform-pricing-tools.md) — Pricing configuration.

- [[source-stripe-connect-margin-reports#November 2026 Connect Margin Reports]] — Dated reporting dimensions and margin reconciliation scope.

## Raw Sources

- [[raw/stripe-connect-dashboard-grow-your-connect-business-2026-11-07|Connect Platform Growth Studio, captured 2026-11-07]]
