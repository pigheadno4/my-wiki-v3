---
title: "November 2026 Connect Dashboard individual account management"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/dashboard/managing-individual-accounts"
raw_files:
  - "stripe-connect-dashboard-managing-individual-accounts-2026-12-29.md"
  - "stripe-connect-platform-controls-for-stripe-dashboard-accounts-2026-11-07.md"
  - "stripe-connect-dashboard-managing-individual-accounts-2026-11-07.md"
tags: [stripe, connect, dashboard, verification, connected-accounts]
---

## December 29, 2026 · Manage individual accounts

Platform users can inspect individual connected accounts in the Stripe Dashboard and act on requirements that could restrict capabilities. The December guide specifies regional inactivity periods and allows Account Debits across supported cross-border corridors as well as within a region.

- Dashboard creation requires an Administrator or Developer and a completed platform profile. Platforms in France must use the Create Account API with Stripe-hosted onboarding or API onboarding using account tokens. Express or full Dashboard access generates a one-time onboarding link for the holder. With no Dashboard access, creation is immediate and onboarding remains to be completed.
- Sending or pulling funds requires at least Administrator privileges. Direct transfers to a connected account’s bank or debit card and pulls from its Stripe balance require platform liability for negative balances. Account Debits require legally binding consent and incur an additional cost. Removing a business owner is irreversible. Disconnecting a full-Dashboard account permanently loses platform-controlled settings, even after reconnection, while the Stripe account continues independently.

On November 7, 2026, the guide gave 540 inactive days for holding some verifications and limited Account Debits to the same region (lines 30, 121). On December 29, 2026, it gives Europe 180 or 240 days depending on hosted Dashboard access and everywhere else 540 days. It adds supported cross-border corridors, lists Australia and replaces Europe with the EEA, Switzerland and the UK (lines 27, 115). It also names the `Stripe-Account` header and explains that emailing Stripe from a connected account’s case opens a new case in the platform’s Support Center (November lines 34, 48 and December lines 31, 45).

Evidence — [[raw/stripe-connect-dashboard-managing-individual-accounts-2026-12-29|Manage individual accounts, December 29]] · December 29, 2026, lines 13–19, 23–27, 31–45, 52–78, 82–99, 103–117 and 121–125.

Related — [[stripe]] · [[stripe-connect-accounts]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect Dashboard individual account management

The November 7, 2026 [[stripe|Stripe]] guide documents operations on one connected account of a platform. Dashboard account creation requires an Administrator or Developer and a completed platform profile. The guide excludes platforms in France from Dashboard creation and directs them to the Create Account API with hosted onboarding or API onboarding with Account Tokens. Express or full Dashboard access generates a one-time link for the account holder to complete onboarding. With Dashboard access **None**, the Dashboard creates the account immediately for follow-on onboarding (raw lines 9–22).

- [[source-stripe-connect-dashboard-review-actionable-accounts#November 2026 Connect actionable account review]] — This separate actionable-account guide lists region-specific verification periods.

### Find accounts and act on requirements

Use search or the Connected accounts list. **Actions required** shows open account requirements or Stripe information requests, their status and due dates, and affected capabilities. It orders Stripe information requests before past due, currently due, future, and eventually due requirements. Depending on the issue and account setup, the operator can submit information, generate a remediation link specific to the account, or contact Stripe Support (raw lines 24–30 and 53–81).

The individual-account guide says some verifications are put on hold after 540 days without activity. The separate [actionable accounts guide](../../raw/stripe-connect-dashboard-review-actionable-accounts-2026-11-07.md#L71-L96) gives 180 days for European accounts with hosted Dashboard access, 240 days without it, and 540 days elsewhere. Keep the short note and the separately scoped thresholds distinct (individual-account raw line 30, actionable-accounts raw lines 71–96).

**View Dashboard As** can display the full Stripe Dashboard for Express or Custom accounts and therefore may differ from the account holder's UI. The support view covers the past 90 days for accounts with a Stripe-hosted Dashboard, except accounts with a current or former multi-platform connection, platform accounts, and accounts that opted out. Extra context sent through the Support email form is hidden from the connected account (raw lines 32–48).

- [[source-stripe-connect-manage-connected-account-payouts#November 2026 Connect platform pause of payments or payouts]] — Platform controls for pausing and resuming connected-account payments or payouts.

### Owner records, balances and disconnection

Update profile details or the payout schedule where the platform collects requirements. Removing a business owner from Personal details is irreversible in the guide. Capabilities can be requested or removed from the Capabilities section. Accounts v2 shows them by configuration or under **Additional capabilities** (raw lines 83–102).

Sending funds draws from the platform balance and requires at least Administrator privileges. Sending directly to a connected account's bank or debit card and pulling from its balance are scoped to platform responsibility for negative balances. Pulling via Account Debits also requires Administrator, legally binding consent and supported same-region accounts (raw lines 107–123).

Removing a full-Dashboard connected account disconnects it. It disappears from the platform list and the platform loses payment and API access plus its controlled settings, even if it reconnects. The Stripe account still functions independently. Disconnection, business-owner removal and Reject API operations have separate scopes (raw lines 125–131).

### November 2026 platform controls for Stripe Dashboard accounts

The November 7, 2026 guide describes platform controls for connected accounts with the **full Stripe Dashboard**. It dates the restriction on `read_write` OAuth platforms connecting accounts controlled by another platform to June 2021. See [[source-stripe-connect-oauth-reference#November 2026 Connect OAuth reference|Connect OAuth scope]].

The extensions setting defaults new connected accounts to the configured access level. Platforms can separately change an individual account. Full access permits reads and writes, read-only permits reads, and **None** blocks new installations. Full access is unavailable when the platform owns loss liability. If the platform collects fees and enables full access, it might pay more for off-platform usage. Revoking the ability to install new full-access extensions leaves previously installed extensions usable. See [the extension settings](../../raw/stripe-connect-platform-controls-for-stripe-dashboard-accounts-2026-11-07.md#L13-L29).

Platforms can adjust payout timing and initiate payouts through the Dashboard or API. Restricting connected-account schedule edits still allows manual payouts. The guide routes requests for stronger controls to Stripe Support and does not establish their availability. Platform controls also allow consolidated Dashboard and Sigma reporting, and icon and color co-branding for newly onboarding accounts. The platform can limit which Terminal reader SKUs appear in the Dashboard hardware shop and the embedded Terminal Hardware Shop. See [payout, reporting, branding and hardware controls](../../raw/stripe-connect-platform-controls-for-stripe-dashboard-accounts-2026-11-07.md#L31-L58).

Dashboard removal revokes platform access in the same way as OAuth deauthorization. It permanently resets all platform controls, including payout timing, even if the connected account later reconnects. The Stripe account otherwise continues to function. See [account removal](../../raw/stripe-connect-platform-controls-for-stripe-dashboard-accounts-2026-11-07.md#L60-L64).

## Related Pages

- [[source-stripe-connect-accounts-v2-connected-account-configuration#Dashboard and KYC]] — Account configuration and KYC responsibility.
- [[source-stripe-api-accounts-object#Requirements and field visibility]] — Accounts v1 requirement fields and access.
- [[source-stripe-api-account-reject#Dashboard and reversal routes]] — Separate account rejection workflow.
- [[source-stripe-connect-account-debits#November 2026 Connect Account Debits]] — Separate consent, scope and debit behavior.

## Raw Sources

- [[raw/stripe-connect-dashboard-managing-individual-accounts-2026-12-29|December 29, 2026 · Manage individual accounts]]

- [[raw/stripe-connect-dashboard-managing-individual-accounts-2026-11-07|Managing individual connected accounts, captured 2026-11-07]]
- [[raw/stripe-connect-platform-controls-for-stripe-dashboard-accounts-2026-11-07|Connect platform controls for full Stripe Dashboard accounts (2026-11-07)]]
