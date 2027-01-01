---
title: "Stripe — Reconcile your balance with Revenue Recognition"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/data-reconciliation"
raw_files:
  - "stripe-revenue-recognition-data-reconciliation-2026-11-07.md"
tags: [stripe, revenue-recognition-reports]
---

## Overview

The November 7, 2026 guide explained how to reconcile Revenue Recognition cash and fees with the Balance summary report, account for corrections and investigate discrepancies. It documented a separate gross cash comparison and a limitation on fee reconciliation for periods before March 2025.

## Key takeaways and detail locators

- **Cash comparison.** Compare cash in the Revenue Recognition balance sheet summary with the net total in the Balance summary report’s **Balance change from activity** summary. For both cash and fee comparisons, use the Revenue Recognition currency and UTC in the Balance summary export. (L49–56, L101)
- **Timing and unpaid invoices.** The reports used different payment timestamps. Long processing times could cause mismatches, so the guide recommended checking settled and available timestamps. Revenue Recognition continued to recognize unpaid open invoices that had not become `void` or `uncollectible`. The Balance summary excluded the uncollected revenue. Stripe recommended leaving invoices open only when payment was expected. (L15–21)
- **Corrections.** The Balance Sheet excluded corrections. The debits and credits report recorded them separately in the period when they were made. Export that period with **Entries** set to **Corrections**, widening the range as needed. Match **Group Report By** across exports and sum corresponding records using at least `accounting_period`, `currency`, `debit`, `credit` and `amount`. (L23–41)
- **Cash before March 2025.** The balance sheet reflected gross transactions. Exclude the `fee`, `network_cost`, `contribution` and `financing_paydown` rows from the Balance summary **Gross** total. In the example, +60 − (−10) − (−10) − (−10) − (−10) = +100 USD, matching balance sheet cash. (L58–93)
- **Fee calculation.** In the Balance summary export, use **Reporting Category** to identify those same four rows. Add their **Gross** amounts to the **Fee** amount on the `total` row. The example produced −1011.90, corresponding to a 1011.90 debit to Fees expense and credit to Cash in the debits and credits summary. (L95–125)
- **Fees before March 2025.** Revenue Recognition excluded those four categories by default, leaving cash overstated. Revenue Recognition also omitted Stripe fees from reports for payments processed before the cutoff to avoid partial totals. This could cause discrepancies when fees appeared in later periods, for example during disputes. The guide said the debits and credits and Balance summary reports could not be reconciled for fees before March 2025. It mentioned contacting support to apply Stripe fees across all accounting periods but did not explain whether that would resolve the reconciliation limitation. (L43–45, L127–131)

## Related

- [[stripe]]
- [[stripe-revenue-recognition-reports]]

## Raw Sources

- [[raw/stripe-revenue-recognition-data-reconciliation-2026-11-07|revenue-recognition/data-reconciliation · 2026-11-07]]
