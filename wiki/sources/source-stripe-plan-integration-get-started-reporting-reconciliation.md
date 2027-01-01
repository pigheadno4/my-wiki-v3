---
title: "Stripe — Reporting and reconciliation"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/plan-integration/get-started/reporting-reconciliation"
raw_files:
  - "stripe-plan-integration-get-started-reporting-reconciliation-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## Overview

The November 7, 2026 integration planning guide explained how payout selection affected transaction matching, how to choose and automate financial reports, and how to reconstruct balances or build custom reports with Sigma.

## Key takeaways and detail locators

- Automatic payouts preserved transaction associations. For custom reporting, the guide recommended asynchronous retrieval after a `payout.paid` or `payout.reconciliation_completed` webhook. The server example used `payout` as a query parameter on `GET /v1/balance_transactions`. Stripe recommended automatic pagination for large results. Manual payouts lacked transaction-level reporting for their constituent funds because the account holder chose the amount (L13–34, L38–40).
- The guide described Instant Payouts to supported debit cards under automatic payouts, subject to regional availability. Requests could be made around the clock, including weekends and holidays. Funds typically appeared in the associated bank account within 30 minutes (L36).
- Balance reports summarized or itemized balance changes for closing the books. Reconciliation reports grouped similar data to distinguish transactions already paid out from those awaiting payout. The guide described Dashboard access and programmatic requests and downloads through the Reporting API (L52–61).
- Report automation used notifications that new reporting data was available, distinct from the payout events above. The single-payout settlement example posted `payout_reconciliation.by_id.itemized.4` and interval boundaries to `/v1/reporting/report_runs`. It supplied no payout ID and did not explain how the payout was selected (L63–74).
- Stripe automatically created immutable balance transactions for credits and debits. A refund generated a new offsetting entry. Replaying entries through a chosen time could reconstruct the balance then. Most reports used a `txn_***` object for each line (L76–85).
- Sigma offered custom ANSI SQL queries in the Dashboard, CSV exports and scheduled delivery by email or webhook. After activation under **Settings > Sigma**, data could take up to 24 hours to become queryable. Account users with permission to view reports could write and run queries (L87–93).

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-plan-integration-get-started-reporting-reconciliation-2026-11-07|plan-integration/get-started/reporting-reconciliation · 2026-11-07]]
