---
title: "November 2026 Connect Dashboard reporting and metrics"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/dashboard/understand-your-connect-business"
raw_files:
  - "stripe-connect-dashboard-understand-your-connect-business-2026-11-07.md"
tags: [stripe, connect, dashboard, financial-reporting, metrics]
---

## November 2026 Connect Dashboard reporting and metrics

The November 7, 2026 [[stripe|Stripe]] guide describes the Connect overview Dashboard. Sections vary by integration. **Gross payment volume** is the payments processed by connected accounts. **Gross transfer volume** is the amount the platform transfers to them. The payment volume experience also shows Performance when enabled. Both Performance and Account growth use monthly data published seven days after month-end (raw lines 9–32 and 64–68).

### Performance metrics and coverage

| Metric | Displayed formula |
| --- | --- |
| Revenue | Collected fees − refunded fees − reversed account debits − reversed transfers from accounts. |
| Margin | Revenue − Stripe fees − network fees. |
| Payment take rate | Payments-only margin ÷ gross payment volume × 10,000, expressed in basis points. |

The margin prose describes total collected fees minus Stripe and network fees, and the displayed formula uses the defined revenue metric. Revenue and margin cover fees from payments and other Stripe products, while take rate uses payments-only margin. The guide gives no zero-volume or currency aggregation rule (raw lines 34–46).

Performance includes direct charges facilitated by the platform, destination charges with application fees with or without `on_behalf_of`, and separate charges and transfers with `source_transaction`. It excludes direct charges on the platform, direct charges initiated by the connected account, and direct charges for accounts no longer connected (raw lines 48–62).

Account growth shows additions and top accounts or changes by payments, transfers, revenue and margin. Tasks depend on the account types supported and are hidden when none are open. Opportunities show potential actions, such as offering Instant Payouts (raw lines 64–78).

- [[source-stripe-connect-supported-embedded-components-reporting-chart#November 2026 Connect embedded reporting chart]] — Connect Reporting Chart configuration, permissions and scoped metric access.

## Related Pages

- [[stripe-financial-reporting#Related routes]] — Separate reporting and report-result retrieval.
- [[source-stripe-connect-charges#Direct and indirect charges]] — Connect charge model terminology.
- [Platform earnings report](https://docs.stripe.com/connect/platform-earnings-report.md) — Separate reporting detail.

## Raw Sources

- [[raw/stripe-connect-dashboard-understand-your-connect-business-2026-11-07|Connect Dashboard reporting and metrics, captured 2026-11-07]]
