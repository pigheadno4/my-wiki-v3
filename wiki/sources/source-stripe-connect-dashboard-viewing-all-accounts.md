---
title: "November 2026 Connect Dashboard connected account list"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/dashboard/viewing-all-accounts"
raw_files:
  - "stripe-connect-dashboard-viewing-all-accounts-2026-11-07.md"
tags: [stripe, connect, dashboard, connected-accounts, account-status]
---

## November 2026 Connect Dashboard connected account list

The November 7, 2026 [[stripe|Stripe]] guide describes the Connect Dashboard list. Status tabs show counts, support filters and sorting, and preserve column choices by tab. Organizations can view accounts across platforms and filter by platform. Account creation is available at platform level. Most account data appears within one minute according to the guide, while transaction-related information such as balances can take up to half a day (raw lines 7–17).

### Tabs and column scope

**Restricted** covers current capability restrictions and **Restricted soon** covers expected ones. A non-date threshold can leave the next due date blank. **Accounts to review** combines the two. **In review** concerns Stripe verification or risk review and may show other open requirements. The guide gives 24–48 hours as typical, variable review time. **Rejected** shows who rejected the account, the date and reason if recorded. **Enabled** may include eventually due requirements. **Radar rule matches** appears only when the platform uses Radar (raw lines 36–131).

The payment balance column combines pending and available Stripe balances and converts the total into the platform's default currency. Gross volume is shown in the platform's default currency only for platform-controlled connected accounts. These are Dashboard display and timing definitions. Account API readiness and review outcomes need separate evidence (raw lines 17 and 23–34).

## Related Pages

- [[source-stripe-connect-dashboard#Related Pages]] — Connect Dashboard guide and status badge navigation.
- [[source-stripe-connect-api-onboarding#Reverification, readiness and remediation]] — Programmatic readiness and verification.
- [[source-stripe-api-accounts#Summary]] — Accounts v1 API overview.

## Raw Sources

- [[raw/stripe-connect-dashboard-viewing-all-accounts-2026-11-07|Connect Dashboard connected account list, captured 2026-11-07]]
