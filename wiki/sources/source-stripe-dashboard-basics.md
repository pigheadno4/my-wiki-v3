---
title: "Stripe Web Dashboard Basics"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/dashboard/basics"
raw_files:
  - "stripe-development-dashboard-2026-11-07.md"
  - "stripe-development-dashboard-request-logs-2026-11-07.md"
  - "stripe-dashboard-basics-2026-11-07.md"
tags: [stripe, dashboard, organizations, workbench, sandbox]
---

## November 2026 Stripe Web Dashboard basics

The November 7 [[stripe|Stripe]] Dashboard tour describes account configuration, resource navigation, transaction search, team access and integration monitoring. It lists official support for the last 20 major versions of Chrome, Firefox and Edge, and the last four major Safari versions. Press `?` for keyboard shortcuts. Home shows business metrics and notifications and supports selectable widgets. Balances covers top-ups, payouts and transaction history; Transactions shows payments, fees and transfers. [Browser support and navigation](../../raw/stripe-dashboard-basics-2026-11-07.md#L9-L38)

### Organization and account scope

Organizations centralize reporting, operations and team management across accounts. The organization Dashboard lists payments across accounts with an account filter, and shows shared and unshared customer records across accounts. The individual account's **Customers** page is required to create, export or analyze customers. Product areas lead to Billing, Reporting and Sigma, among other tools. Team members can have different access levels; the tour links out to the role definitions. [Payments and Customers](../../raw/stripe-dashboard-basics-2026-11-07.md#L36-L52) · [Reporting](../../raw/stripe-dashboard-basics-2026-11-07.md#L74-L86) · [Team access](../../raw/stripe-dashboard-basics-2026-11-07.md#L110-L132) · [Organizations](../../raw/stripe-dashboard-basics-2026-11-07.md#L186-L188)

- [[source-stripe-data-sigma-organizations#November 2026 Stripe Sigma for organizations]] — Organization-wide Sigma query selection, attribution and scope.

- [[raw/stripe-get-started-account-2026-11-07]] — Stripe account setup and administration navigation.

- [[source-stripe-get-started-account-checklist#November 2026 Stripe account checklist]] — Account setup checklist with dated descriptor and payout schedule qualifications.

- [[source-stripe-get-started-account-multiple-accounts#November 2026 managing multiple Stripe accounts]] — Multiple account ownership, administration and related Organization routes.

- [[source-stripe-get-started-account-orgs#November 2026 Stripe organizations overview]] — Organization use cases, account management and setup boundaries.

- [[source-stripe-get-started-account-orgs-build#November 2026 building with Stripe organizations]] — Organization integration, API scopes and account boundaries.

- [[source-stripe-get-started-account-orgs-setup#November 2026 setting up a Stripe organization]] — Organization account topology, membership and setup constraints.

- [[source-stripe-get-started-account-orgs-sharing-customers-payment-methods#November 2026 Stripe organization customer and payment method sharing]] — Organization customer sharing configuration, eligibility and dependent payment methods.

- [[source-stripe-get-started-account-orgs-sharing-customers-payment-methods-how-sharing-works#November 2026 Stripe organization sharing behavior]] — Shared customer and payment method behavior across organization accounts.

- [[source-stripe-get-started-account-orgs-sso#November 2026 Stripe organization single sign-on]] — Organization-level SSO setup, scope and consolidation routes.

- [[source-stripe-get-started-account-orgs-sso-consolidation#November 2026 Stripe organization SSO consolidation]] — Organization SSO migration and consolidation administration.

- [[source-stripe-get-started-account-orgs-team#November 2026 Stripe organization team access]] — Organization roles, member access and account scope.

- [[source-stripe-get-started-account-set-up#November 2026 setting up a Stripe account]] — Direct account setup, testing and activation workflow.

- [[source-stripe-get-started-account-sso#November 2026 Stripe account single sign-on]] — Account SSO settings, enforcement and identity-provider boundaries.

- [[source-stripe-get-started-account-sso-entra-id#November 2026 Stripe SSO with Microsoft Entra ID]] — Microsoft Entra ID SAML setup and administrator scope.

- [[source-stripe-get-started-account-sso-google-workspace#November 2026 Stripe SSO with Google Workspace]] — Google Workspace account SSO setup and administrator scope.

- [[source-stripe-get-started-account-teams-roles#November 2026 Stripe account user roles]] — Account Dashboard roles, privileges and scope.

### Monitoring and mobile

The guide routes to Workbench via **Beta features** and describes viewing API and webhook usage, API errors and request logs. The logs include details for successful and failed API-key requests and Stripe's responses. Use Sandboxes to test independently of live transactions and real data. [Workbench and sandbox scope](../../raw/stripe-dashboard-basics-2026-11-07.md#L158-L164)

In the dated mobile comparison, both iOS and Android list Tap to Pay, manual card entry and invoices. Payment Links, including QR codes, and subscriptions are marked iOS-only in the table. [Mobile capabilities](../../raw/stripe-dashboard-basics-2026-11-07.md#L166-L184)

- [[raw/stripe-development-dashboard-events-2026-11-07]] — Legacy Dashboard event-inspection navigation.

- [[raw/stripe-get-started-account-2026-11-07]] — Stripe account setup and administration navigation.

- [[raw/stripe-get-started-test-developer-integration-2026-11-07]] — Dated sandbox and Workbench developer tour.

- [[source-stripe-health-alerts#November 2026 Stripe health alerts]] — Health alert scope, delivery and visibility.

#### November 2026 Dashboard request logs

The November 7 request-log guide identifies Workbench as the Developers Dashboard replacement and says new Stripe accounts have it enabled by default. The setting is in **Developers** preferences. It routes API v2 request logs to Workbench because they do not appear in the Developers Dashboard (raw lines 5–15).

The legacy guide lists logged examples from Stripe CLI calls and triggers, user actions on an app or website, and Dashboard resource modifications. An API request can specify `Stripe-Version`; otherwise Stripe uses the account default. The guide recommends Workbench for more detail about API versions used by recent requests (raw lines 17–37).

For legacy diagnostics, the **Source** filter distinguishes Dashboard and API. Other filters cover resource ID, date, status, method, endpoint, API version, error type, error code and IP address. **Recent errors** shows the failed request payload and reason (raw lines 39–74). See [[source-stripe-api-v2-overview#Events, testing, and logs|API v2 events, testing and logs]] for the API v2 route.

## Related Pages

- [[source-stripe-connect-dashboard]]
- [[source-stripe-dashboard-search#November 2026 Stripe Dashboard search]]
- [[source-stripe-assistant]]

## November 2026 legacy Stripe Developers Dashboard

The November 7 Developers Dashboard guide says Workbench replaces the Developers Dashboard and is enabled by default for new Stripe accounts. The Dashboard's **Developers** preferences control the setting. The legacy Developers Dashboard omits API v2 request logs and thin events and lacks event destinations. The guide routes v2 request logs and viewing thin and snapshot events to Workbench. It also routes sending thin events through webhooks, Amazon EventBridge or Azure Event Grid to Workbench (raw lines 5–15).

The legacy guide covers request failure diagnostics, default and used API versions, request filtering, event payloads and webhook monitoring. It describes combining the Dashboard and Stripe CLI for local webhook testing. It documents a publishable and secret key pair for each sandbox and for live mode, and routes key expiry, IP restrictions and restricted keys through the Dashboard (raw lines 17–32). See [[source-stripe-api-v2-overview#Events, testing, and logs|API v2 events, testing and logs]] for the separate API v2 monitoring overview.

## Raw Sources

- [[raw/stripe-development-dashboard-2026-11-07|November 2026 capture]]

- [[raw/stripe-development-dashboard-request-logs-2026-11-07|November 2026 capture]]

- [[raw/stripe-dashboard-basics-2026-11-07|Web Dashboard overview]]
