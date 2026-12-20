---
title: "November 2026 Connect Dashboard status badges and branding"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/dashboard"
raw_files:
  - "stripe-connect-dashboard-2026-11-07.md"
tags: [stripe, connect, dashboard, connected-accounts, branding]
---

## November 2026 Connect Dashboard status badges and branding

The November 7, 2026 [[stripe|Stripe]] guide describes using the Connected accounts Dashboard to find and support connected accounts. The list includes account status and payments balance, with filters and sorting for status, restrictions and largest accounts. Separate views cover compliance changes and individual account actions (raw lines 9–23).

### Status badges

The Dashboard badge overview excludes local payment methods. Consult capability settings for the full list, and **Actions required** for the connected account's outstanding information or rejection detail (raw lines 25–54).

| Badge | Meaning in this capture |
| --- | --- |
| Restricted | At least one inactive capability, excluding inactive payment methods. |
| Restricted soon | Currently due requirements with an upcoming deadline. |
| In review | Stripe is verifying information, checking watchlists, or reviewing suspected fraud. Timing varies by requirement and is typically 24–48 hours. |
| Enabled | All applicable capabilities are enabled, excluding payment methods. Potential requirements can still become currently due at the stated payment-volume threshold. |
| Rejected | Stripe or the platform rejected the account. Hover over the badge to see which. |

For a potentially due requirement in the Enabled branch, Accounts v2 uses `requirements.entries` with `minimum_deadline.status=eventually_due`. Accounts v1 uses `requirements.eventually_due`. The guide does not specify the payment-volume threshold or show a particular account's readiness (raw lines 46–54).

### Platform branding

In Connect's onboarding interface settings, **Customize** → **Copy platform branding** applies the platform's branding to newly created accounts. For an existing connected account, the guide routes to Account Update with `settings.branding` in v1 or `configuration.merchant.branding` in v2 (raw lines 56–65).

## Related Pages

- [[source-stripe-connect-api-onboarding#Reverification, readiness and remediation]] — Verification, readiness and recovery.
- [[source-stripe-api-accounts-update#Onboarding and field restrictions]] and [[source-stripe-api-v2-core-accounts-update#Update a configured Account]] — Account Update references.
- [Viewing all accounts](https://docs.stripe.com/connect/dashboard/viewing-all-accounts.md) and [Managing individual accounts](https://docs.stripe.com/connect/dashboard/managing-individual-accounts.md) — Detailed Dashboard procedures.

- [[raw/stripe-connect-dashboard-review-compliance-information-2026-11-07]] — Exact Connect compliance Dashboard, high-balance restrictions and per-requirement breakdown capture.

## Raw Sources

- [[raw/stripe-connect-dashboard-2026-11-07|Connect Dashboard status badges and branding, captured 2026-11-07]]
