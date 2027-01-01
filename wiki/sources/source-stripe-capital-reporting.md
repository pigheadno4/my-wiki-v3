---
title: "Stripe — Capital Metrics and Platform Earnings"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/reporting"
raw_files:
  - "stripe-capital-reporting-2026-11-07.md"
tags: [stripe, capital, connect, reporting, sigma, revenue-share]
---

## Dashboard funnel, eligibility and export

The November 7, 2026 [[stripe|Stripe]] [[stripe-capital|Capital]] guide says Dashboard metrics refresh nightly. Active offers and in-progress financing are current-state counts, while fully repaid financing is lifetime. Monthly originations measure disbursed financing and platform earnings report monthly revenue share paid out. Rolling 30-day conversion divides accepted offers by total offers. Estimated eligible accounts count accounts that would have received an offer in the past 30 days. A separate download lists currently eligible connected accounts and email addresses. If no owner is specified, Stripe uses the support alias for offer emails (raw lines 9–41).

The Financing offers tab lists and filters individual offers and exposes offered and accepted terms, application and email-click indicators, and paydown history. CSV export applies selected time zone, date range and columns (raw lines 43–74 and 90–95).

> [!warning] Different refill progress descriptions
> The Dashboard guide describes refills as usually around 75% paid (raw line 58). The separate [[source-stripe-capital-how-capital-for-platforms-works|Capital for platforms overview]] describes approximately 80% ([overview raw lines 282 and 294–298](../../raw/stripe-capital-how-capital-for-platforms-works-2026-11-07.md#L294-L298)). These descriptions do not establish a universal eligibility threshold.

## Dashboard status and Sigma datasets

Dashboard `Accepted` is application submitted and pending review. `Paid out` follows review and disbursement. The Dashboard labels full payment **Fully paid down**, and says an expired offer is no longer accessible to the connected account. The separate Financing Summary API uses `accepted` for active financing already paid out ([Summary raw lines 41–51](../../raw/stripe-api-capital-financing-summary-object-2026-11-07.md#L41-L51), reporting raw lines 76–88).

After enabling Sigma, use `financing_offers` for offer and accepted terms, `financing_balances` for daily snapshots from payout through full payment, and `connected_account_financing_transactions` for payouts, paydowns and reversals, mirroring the Financing Transactions API. The dashboard schema links carry table-level detail (raw lines 97–111).

## Platform earnings label boundary

Stripe says it calculates earnings per financing and pays monthly at the start of the month. Earnings before February 25, 2026 retain `type=stripe_fee` and `reporting_category=fee`. Starting February 25, both labels are `revenue_share`. Look in Balance activity for Capital Revshare or download the Revenue share file from Balance Report activity (raw lines 113–140).

## Related Pages

- [[stripe-capital#Marketing and reporting]] — Capital reporting and metrics.
- [[source-stripe-api-capital-connect-financing-object]] — separate Financing Offer status.
- [[source-stripe-api-capital-financing-summary-object#Summary status]] — separate active financing status.
- [[source-stripe-capital-refills]] — refinance and stacked refill mechanics.
- [Capital reporting and reconciliation](https://docs.stripe.com/capital/reporting-and-reconciliation.md) — transaction-level reconciliation.

## Raw Sources

- [[raw/stripe-capital-reporting-2026-11-07|Stripe — Capital Metrics and Platform Earnings, captured November 7, 2026]]
