---
title: "November 2026 Express Dashboard"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/express-dashboard"
raw_files:
  - "stripe-connect-express-dashboard-2026-12-29.md"
  - "stripe-connect-express-dashboard-2026-11-07.md"
tags: [stripe, connect, express-dashboard, payouts, authentication]
---

## December 29, 2026 · Express Dashboard

Connected accounts use Stripe’s Express Dashboard to monitor earnings, payments, balances and payouts. Stripe recommends that platforms generate single-use, account-specific access links using Account Links v2 with `account_dashboard` for Accounts v2 or Login Links v1 for Accounts v1.

- Direct sign-in is limited to live accounts. Sandbox accounts need a platform-generated link matching their API model. Connected accounts authenticate by SMS or email in a supported browser. Embedded web views are unsupported (lines 76–97).
- Connected accounts can choose supported settlement currencies with **Manage currencies** and convert available funds between eligible enabled currencies with **Convert**. The platform must enable multi-currency settlement for settlement currency management. The guide links to requirements and an access request without confirming general availability (line 35).

On November 7, 2026, the guide described login links without distinguishing API models and required a login link for sandbox access (lines 88–100). On December 29, 2026, it specifies Dashboard Account Links for Accounts v2 and login links for Accounts v1, including in sandboxes. Direct sign-in remains live-only (lines 76–91). The November private-preview notice and email registration example (lines 35–47) give way to December instructions for selecting settlement currencies and converting funds, with a platform enablement condition and an access-request link (line 35). This does not establish a preview exit.

Evidence — [[raw/stripe-connect-express-dashboard-2026-12-29|Express Dashboard, December 29]] · Balance, lines 33–35. Platform links and Direct access, lines 78–93. Supported browsers, lines 95–97.

Related — [[stripe]] · [[stripe-connect-express-dashboard]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Express Dashboard

The November 7, 2026 [[stripe|Stripe]] guide describes the Express Dashboard available to connected accounts. It shows balance transactions, net volume, payment history, balances and payouts. Refunds, disputes, manual payout and schedule controls depend on the relevant settings. Where Stripe bears connected-account negative balance liability, the guide says the platform cannot disable **View payments**, **Issue refunds**, **Manage disputes** or **Top up refunds and disputes balance**. Receiving, settling and converting currencies under Balances is private preview (raw lines 9–47).

### Reports, requirements and account settings

**Balance summary** covers balance activity. **Payout reconciliation** covers automatic payouts and their transactions. Manual payout schedules show only Balance summary. Notification banner handles currently due requirements, risk interventions and compliance updates. The task list includes a prompt for missing eventually due information only when the setting is enabled. The profile's Express Dashboard color scheme defaults to system (raw lines 49–59 and 74–84).

Connected accounts can edit personal, business and payout details. If **Close account** is enabled, the guide describes self-closure through the Express Dashboard. It calls for `account.application.deauthorized` via a Connect webhook for Accounts v1 or `v2.core.account.closed` via an event destination for Accounts v2 (Express raw lines 61–72). The separate [[source-stripe-api-v2-core-accounts-close#Eligibility and errors|platform Accounts v2 Close API]] lists HTTP 400 `stripe_loss_liable_cannot_be_deleted` for an account with a Dashboard and Stripe-owned losses. The captures leave their interaction unresolved (Close API raw lines 58–74).

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded balance report]] — Embedded balance report, platform scope and Account Session permission.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded payout reconciliation report]] — Separate Payout Reconciliation report for automatic payouts and the documented Express View reports route.

### Login and browser scope

The guide recommends single-use, account-specific Login Links from the platform application, with SMS or email authentication. Direct login uses the account email and an SMS or email code, and is limited to live accounts. Sandbox accounts access Express using a Login Link. The Dashboard runs in a supported standalone web browser. Embedded mobile and desktop web views are unsupported. The capture gives no observed login, preview grant, account closure or event delivery (raw lines 86–106).

## Related Pages

- [[source-stripe-connect-integrate-express-dashboard#November 2026 Connect Express Dashboard Login Links]] — Separate Login Link walkthrough.
- [[source-stripe-connect-accounts-v2-connected-account-configuration#Dashboard and KYC]] — Dashboard access configuration.
- [[source-stripe-connect-customize-express-dashboard#November 2026 Express Dashboard customization]] — Branding and feature settings.

## Raw Sources

- [[raw/stripe-connect-express-dashboard-2026-12-29|December 29, 2026 · Express Dashboard]]

- [[raw/stripe-connect-express-dashboard-2026-11-07|Express Dashboard, captured 2026-11-07]]
