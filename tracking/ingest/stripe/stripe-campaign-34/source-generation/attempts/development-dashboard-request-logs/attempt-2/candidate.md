---
title: "Stripe Web Dashboard Basics"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/dashboard/basics"
raw_files:
  - "stripe-development-dashboard-request-logs-2026-11-07.md"
  - "stripe-dashboard-basics-2026-11-07.md"
tags: [stripe, dashboard, organizations, workbench, sandbox]
---

## November 2026 Stripe Web Dashboard basics

The November 7 [[stripe|Stripe]] Dashboard tour describes account configuration, resource navigation, transaction search, team access and integration monitoring. It lists official support for the last 20 major versions of Chrome, Firefox and Edge, and the last four major Safari versions. Press `?` for keyboard shortcuts. Home shows business metrics and notifications and supports selectable widgets. Balances covers top-ups, payouts and transaction history; Transactions shows payments, fees and transfers. [Browser support and navigation](../../raw/stripe-dashboard-basics-2026-11-07.md#L9-L38)

### Organization and account scope

Organizations centralize reporting, operations and team management across accounts. The organization Dashboard lists payments across accounts with an account filter, and shows shared and unshared customer records across accounts. The individual account's **Customers** page is required to create, export or analyze customers. Product areas lead to Billing, Reporting and Sigma, among other tools. Team members can have different access levels; the tour links out to the role definitions. [Payments and Customers](../../raw/stripe-dashboard-basics-2026-11-07.md#L36-L52) · [Reporting](../../raw/stripe-dashboard-basics-2026-11-07.md#L74-L86) · [Team access](../../raw/stripe-dashboard-basics-2026-11-07.md#L110-L132) · [Organizations](../../raw/stripe-dashboard-basics-2026-11-07.md#L186-L188)

### Monitoring and mobile

The guide routes to Workbench via **Beta features** and describes viewing API and webhook usage, API errors and request logs. The logs include details for successful and failed API-key requests and Stripe's responses. Use Sandboxes to test independently of live transactions and real data. [Workbench and sandbox scope](../../raw/stripe-dashboard-basics-2026-11-07.md#L158-L164)

In the dated mobile comparison, both iOS and Android list Tap to Pay, manual card entry and invoices. Payment Links, including QR codes, and subscriptions are marked iOS-only in the table. [Mobile capabilities](../../raw/stripe-dashboard-basics-2026-11-07.md#L166-L184)

#### November 2026 Dashboard request logs

The November 7 request-log guide identifies Workbench as the Developers Dashboard replacement and says new Stripe accounts have it enabled by default. The setting is in **Developers** preferences. It routes API v2 request logs to Workbench because they do not appear in the Developers Dashboard (raw lines 5–15).

The legacy guide lists logged examples from Stripe CLI calls and triggers, user actions on an app or website, and Dashboard resource modifications. An API request can specify `Stripe-Version`; otherwise Stripe uses the account default. The guide recommends Workbench for more detail about API versions used by recent requests (raw lines 17–37).

For legacy diagnostics, the **Source** filter distinguishes Dashboard and API. Other filters cover resource ID, date, status, method, endpoint, API version, error type, error code and IP address. **Recent errors** shows the failed request payload and reason (raw lines 39–74). See [[source-stripe-api-v2-overview#Events, testing, and logs|API v2 events, testing and logs]] for the API v2 route.

## Related Pages

- [[source-stripe-connect-dashboard]]
- [[source-stripe-dashboard-search#November 2026 Stripe Dashboard search]]
- [[source-stripe-assistant]]

## Raw Sources

- [[raw/stripe-development-dashboard-request-logs-2026-11-07|November 2026 capture]]

- [[raw/stripe-dashboard-basics-2026-11-07|Web Dashboard overview]]
