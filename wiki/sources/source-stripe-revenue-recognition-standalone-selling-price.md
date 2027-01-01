---
title: "Stripe — Standalone selling prices"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/standalone-selling-price"
raw_files:
  - "stripe-revenue-recognition-standalone-selling-price-2026-12-29.md"
  - "stripe-revenue-recognition-standalone-selling-price-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## December 29, 2026 · Standalone selling prices

Stripe Revenue Recognition lets businesses configure standalone selling prices (SSPs) in the Dashboard to allocate bundle revenue by absolute price or percentage, set component recognition schedules and audit journal entries. The December 29, 2026 guide resolves both discrepancies in the desktop bundle example.

- An invoice line item must use the bundle’s specified price ID and its invoice must finalize within the effective period. A product with a rule cannot be a bundle, and bundles cannot be used alongside data imports. (L22–34, L121–125)
- By default, Stripe amortizes recurring components over their individual service periods and recognizes one-off products in full at invoice finalization. Downloaded reports separate journal entries by product. (L42–44, L109–111, L127–129)
- Changing the effective period applies the SSP retroactively. Changes affecting closed periods appear in the first open accounting period. To avoid corrections, the guide advises reopening affected periods before adding a retroactive SSP. (L34, L131–133)

On November 7, 2026, the example listed a three-month warranty but called it a one-year warranty in the prose. February invoice receivables fell by USD 45 despite component reductions totaling USD 450 (L63–67, L75, L84, L93). On December 29, 2026, the prose specifies three months and the invoice shows a USD 450 reduction, matching both component entries (L63–67, L75, L84, L93). These corrections reconcile the example without changing the documented allocation or recognition rules.

Evidence — [[raw/stripe-revenue-recognition-standalone-selling-price-2026-12-29|Standalone selling prices, December 29]] · Examples → Absolute method, L60–94, especially L63, L67, L75, L84 and L93. Product and Effective period, L22–34.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Revenue Recognition guide described how businesses could configure standalone selling prices (SSPs) in the Dashboard to allocate bundle revenue, set recognition schedules for individual components and audit their journal entries.

## Key takeaways and detail locators

- An SSP required both a matching product price ID and an effective period covering the invoice finalization time. Other price IDs for the same product did not qualify. (L22–34)
- Businesses could derive allocation percentages from absolute standalone prices or specify percentages directly. By default, Stripe amortized recurring components over their individual service periods and recognized one-off products in full at invoice finalization. Downloaded reports separated journal entries by product. (L36–44, L109–111, L127–129)
- Updating the effective period applied the SSP retroactively. Changes affecting closed periods appeared in the first open accounting period. The guide advised reopening affected periods before adding a retroactive SSP to avoid corrections. (L34, L131–133)
- A product with a rule could not be configured as a bundle. Bundles could not be used alongside data imports. The guide recommended a chart of accounts for component mapping. (L121–125)
- In the January–March 2026 example, a USD 450 invoice finalized January 1 at 00:00:00 UTC and was paid in February. Standalone prices of USD 400 and USD 100 yielded an 80% desktop and 20% warranty allocation. The desktop earned +360 immediately. Monthly warranty revenue was +31, +28 and +31, with deferred revenue changes of +59, −28 and −31. February cash increased by +450. The same explicit percentages produced the same journal entries in this example. (L48–107)

> [!warning] Contradiction
> The example listed a three-month warranty but called it a one-year warranty in the prose, with recognition through March. February accounts receivable fell by −360 and −90 in the component tables, totaling −450, while the invoice table showed −45. The guide did not resolve either discrepancy. (L63–67, L75, L78–84, L89–94)

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-standalone-selling-price-2026-12-29|December 29, 2026 · Standalone selling prices]]

- [[raw/stripe-revenue-recognition-standalone-selling-price-2026-11-07|revenue-recognition/standalone-selling-price · 2026-11-07]]
