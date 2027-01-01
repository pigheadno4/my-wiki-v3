---
title: "Stripe — Revenue Recognition settings examples"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/revenue-settings/examples"
raw_files:
  - "stripe-revenue-recognition-revenue-settings-examples-2026-12-29.md"
  - "stripe-revenue-recognition-revenue-settings-examples-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## December 29, 2026 · Revenue Recognition settings examples

Enabling Record refunds separately preserves the full refund period’s revenue and reports an offsetting refund separately. In Stripe’s full-refund example, this changes the reported Revenue and Refunds amounts while leaving monthly revenue minus refunds unchanged.

- A customer pays 300 USD for service from January 1 to April 1, 2025. You refund the full amount on February 15.
- By default, Stripe books 103.33 USD to Refunds for January revenue and clears 196.67 USD of deferred revenue. February and March show no revenue.
- With Record refunds separately enabled, Stripe recognizes all 93.33 USD scheduled for February and books 196.66 USD to Refunds for January and February combined. Revenue minus refunds totals 0 USD over the subscription under either setting.

The November 7, 2026 capture ended with discount accounting (L176–200). The December 29, 2026 capture retains that example (L176–200) and adds Record refunds separately (L202–232), showing how the setting affects gross revenue and refund reporting for a full mid-period refund. The added example establishes no rollout date. Revised account labels elsewhere leave the illustrated amounts unchanged, including the functional currency entries in both captures (L168–174).

Evidence — [[raw/stripe-revenue-recognition-revenue-settings-examples-2026-12-29|Revenue Recognition settings examples, December 29]] · Record refunds separately, L202–232. See the assumptions at L208–212, default entries at L214–221, enabled entries at L223–230 and net comparison at L232.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide illustrated how Revenue Recognition settings affected amortization, recoveries, catch-up revenue, long-term deferrals, functional currency accounting and discounts. Its journal entries and balances reflected the assumptions of each example.

## Key takeaways and detail locators

- **Amortization granularity (L9–45).** For a paid 120 USD subscription running from noon UTC on June 15 to noon UTC on October 13, 2026, recognition by second produced +15.50 USD in June and +12.50 USD in October. Daily recognition produced +16.00 and +12.00 respectively. Equal monthly recognition allocated +30.00 each from June through September. Prorating the first and last months produced +15.50, +30.66, +30.66, +30.68 and +12.50 from June through October.
- **Recovered revenue (L47–87).** The documented default booked recoveries from paid uncollectible invoices, won disputes and failed refunds as gains in Recoverables. A four-month, 120 USD subscription started January 1, 2026. The invoice became uncollectible February 1 and payment on March 1 produced +120.00 in Recoverables and +120.00 in Cash. With the setting disabled, recovery before service ended resumed the original schedule. March showed BadDebt −31.00, Revenue +59.00 and DeferredRevenue +30.00, followed by Revenue +30.00 and DeferredRevenue −30.00 in April. Payment in May, after service ended, instead produced BadDebt −31.00 and Revenue +89.00 in May. With gains disabled, failed refunds and won disputes used the Refunds and Disputes accounts respectively.
- **Catch-up revenue (L89–113).** The 92 USD invoice was billed November 1, 2026, finalized and paid for service from October 1, 2026 to January 1, 2027. Service began before finalization. With catch-up enabled, Revenue was +61.00 in November and +31.00 in December. With it disabled, Revenue was +31.00 in October, +30.00 in November and +31.00 in December. UnbilledAccountsReceivable increased by +31.00 in October and reversed by −31.00 in November, when AccountsReceivable increased by +92.00.
- **Long-term deferrals (L115–148).** The paid 730 USD subscription covered January 1, 2026 to January 1, 2028 at 1 USD per day, extending beyond 12 accounting periods. At January 2026 finalization, the example debited AccountsReceivable +730.00 and credited DeferredRevenue and LongTermDeferredRevenue +365.00 each. January recognition debited DeferredRevenue +31.00 and credited Revenue +31.00. Amounts automatically moved into DeferredRevenue as they entered the 12-period horizon. The January 2027 reclassification example debited LongTermDeferredRevenue +31.00 and credited DeferredRevenue +31.00.
- **Balances and refund (L150–158).** The separate balance table showed total recognized revenue, DeferredRevenue and LongTermDeferredRevenue respectively of +31.00, +334.00 and +365.00 after month 1, +181.00, +365.00 and +184.00 after month 6, and +396.00, +334.00 and 0 after month 13. A month 6 refund reversed 181.00 of recognized revenue through a contra entry and canceled both remaining deferred balances of 365.00 and 184.00 USD.
- **Functional currency (L160–174).** With EUR as the functional currency, a three-month invoice created January 1, 2026 for 300 CAD translated to 180 EUR at finalization using 1 CAD = 0.60 EUR. The February 1 payment settled as 204 USD, worth 163.20 EUR at the illustrative rate of 1 USD = 0.80 EUR. February showed AccountsReceivable −180.00, Cash +163.20 and FxLoss +16.80 EUR. Revenue was +60.00 EUR each month from January through March.
- **Discounts (L176–200).** For service from October 1 to December 1, 2025, a 122.00 USD invoice with a 30.50 USD discount was finalized and paid at 91.50 USD. The default recognized net revenue of +46.50 in October and +45.00 in November. Enabling contra revenue recorded gross Revenue of +62.00 and +60.00, Discounts of +15.50 and +15.00, and Deferred discounts of +15.00 and −15.00 respectively.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-revenue-settings-examples-2026-12-29|December 29, 2026 · Revenue Recognition settings examples]]

- [[raw/stripe-revenue-recognition-revenue-settings-examples-2026-11-07|revenue-recognition/revenue-settings/examples · 2026-11-07]]
