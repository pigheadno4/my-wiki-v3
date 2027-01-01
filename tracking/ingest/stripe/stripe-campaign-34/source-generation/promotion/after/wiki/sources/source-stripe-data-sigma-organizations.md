---
title: "Stripe — Query organization accounts with Sigma"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/sigma-organizations"
raw_files:
  - "stripe-data-sigma-organizations-2026-11-07.md"
tags: [stripe, sigma, organizations, reporting]
---

## November 2026 Stripe Sigma for organizations

The November 7 [[stripe]] guide describes querying several accounts in a Stripe organization. Add the intended accounts to the organization and enable Sigma in each account. The operator needs an organization-level role with permission to view reports, such as Analyst. In the Dashboard, select the organization, open **Reporting → Sigma**, then choose **Run on accounts → Select accounts** before running a new, saved or template query (raw lines 5–30).

### Group or filter by account

By default, results include all selected accounts. Group by `merchant_id` to show accounts separately, or filter by `merchant_id` in SQL to restrict the selection further. The first sample sums PaymentIntent amounts created in the last 14 days by merchant and currency. The second sample's prose describes one account, while its SQL filters two account IDs and groups only by currency. Both samples sum PaymentIntent amounts without filtering to successful capture or settlement (raw lines 32–73).

## Related Pages

- [[source-stripe-data-how-sigma-works#Related Pages|Sigma Dashboard and query routes]]
- [[source-stripe-dashboard-basics#Organization and account scope|Organization and account Dashboard scope]]

## Raw Sources

- [[raw/stripe-data-sigma-organizations-2026-11-07|November 2026 capture]]
