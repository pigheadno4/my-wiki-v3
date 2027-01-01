---
title: "Stripe — Activity breakdown"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/activity-breakdown"
raw_files:
  - "stripe-reports-activity-breakdown-2026-12-29.md"
  - "stripe-reports-activity-breakdown-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## December 29, 2026 · Activity breakdown

Stripe’s Dashboard guide shows how to trace platform account report totals to individual transactions. The Payout reconciliation drilldown now lists `trace_id` for an associated automatic payout when the receiving bank or payment network provides it.

- On Balance summary, click amounts in **Balance change from activity**. On Payout reconciliation, click amounts in **Payout reconciliation** or **Ending balance reconciliation**. The breakdown inherits the report’s date range and currency (L19–28).
- Filter by customer, payment method type, country or product. **Download** exports all matching transactions across pages. **Edit columns** controls the on-screen view, with separate column selection for exports (L34–52).
- Only the Payout reconciliation drilldown lists `trace_id`, and it is not marked as a default column (L58–135).

On November 7, 2026, all three drilldown tables listed the same columns, and the closing Balance summary instructions mentioned payout sections despite the narrower access instructions (L25–26, L58–134, L144–145). On December 29, 2026, only the Payout reconciliation table added `trace_id`, and the closing Balance summary instructions now agree with the access section on **Balance change from activity** (L25–26, L58–135, L145–146). Platform account scope, inherited settings, filters and export instructions stayed the same (both captures, L19–52).

Evidence — [[raw/stripe-reports-activity-breakdown-2026-12-29|Activity breakdown, December 29]] · Access activity breakdown (L21–28), Payout reconciliation drilldown (L84–109) and Integrate with other reports (L141–146).

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how platform account users could trace financial report totals to individual transactions in the Dashboard. It limited activity breakdown to platform account reports and documented filtering and CSV exports for reconciliation and analysis.

## Key takeaways and detail locators

- The access instructions directed users to click amounts in **Balance change from activity** on Balance summary, or in **Payout reconciliation** and **Ending balance reconciliation** on the Payout reconciliation report. The breakdown inherited the originating report’s date range and currency (L23–28).
- The closing integration notes also mentioned payout sections on Balance summary, a broader description than the access instructions gave. They did not specify which payout amounts to click there (L25, L140–145).
- Users could filter by customer, payment method type, country or product. Customer search accepted a name, email or ID (L34–41).
- **Download** exported all transactions matching the active filters across every page. **Edit columns** controlled the on-screen view. Export columns could be selected separately, as with itemized reports (L43–52).
- The guide said columns varied by report, although the captured tables listed identical columns and defaults for Balance change from activity (L58–82), Payout reconciliation (L84–108) and Ending balance (L110–134). All three described `amount`, `fee` and `net` in major currency units (L56–134).

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-activity-breakdown-2026-12-29|December 29, 2026 · Activity breakdown]]

- [[raw/stripe-reports-activity-breakdown-2026-11-07|reports/activity-breakdown · 2026-11-07]]
