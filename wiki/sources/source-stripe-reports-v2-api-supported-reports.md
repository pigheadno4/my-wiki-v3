---
title: "Stripe — Deprecated v2 Reporting API supported reports"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/v2-api-supported-reports"
raw_files:
  - "stripe-reports-v2-api-supported-reports-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## Overview

The November 7, 2026 capture documented the deprecated v2 Reporting API catalog, including live mode and sandbox report IDs, connected-account variants and support for aggregated execution. Stripe recommended the Queries and Reports API for new integrations.

## Key takeaways and detail locators

- The guide named [Run a report from the Reports v2 API](https://docs.stripe.com/data/api/reports.md) as its successor. It described a larger catalog with Sigma query templates and an option to view report SQL. The legacy tables below apply only to the v2 Reporting API (L5–17).
- Balance reports listed separate live mode and sandbox IDs for balance summaries, activity changes and payouts, including connected-account variants. Summary reports supported aggregated execution. Itemized reports did not (L19–34).
- Payout reconciliation reports listed both environments’ IDs for ending balance and payout reconciliation, including connected-account variants. Only the summary versions supported aggregated execution (L36–49).
- Fees reports listed live mode IDs and marked sandbox IDs as `Not applicable` for all three entries. Only `all_fees.balance_transaction_created.summary` supported aggregated execution. The itemized entries used balance transaction creation time or fee incurrence time (L51–59).
- Tax reports listed live mode and sandbox IDs for itemized filing, transactions and connected-account transactions. None supported aggregated execution (L61–69).
- Revenue recognition reports listed live mode and sandbox IDs for debits and credits. Only `revenue_recognition.debit_credit_summary` supported aggregated execution. The customer, invoice, invoice line item, price and product breakdowns did not (L71–82).

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-v2-api-supported-reports-2026-11-07|reports/v2-api-supported-reports · 2026-11-07]]
