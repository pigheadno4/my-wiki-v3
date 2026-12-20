---
title: "November 2026 Connect actionable account review"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/dashboard/review-actionable-accounts"
raw_files:
  - "stripe-connect-dashboard-review-actionable-accounts-2026-11-07.md"
tags: [stripe, connect, dashboard, verification, issuing, account-rejection]
---

## November 2026 Connect actionable account review

The November 7, 2026 [[stripe|Stripe]] guide describes reviewing open risk, onboarding and compliance requirements from Connected accounts. **Accounts to review** combines **Restricted** and **Restricted soon**. **Radar rule matches** is available when the platform uses Radar. A custom list is personal to its creator. Volume filtering excludes unavailable volume data, including full-Dashboard accounts without platform controls. A CSV export follows the current filtered view and can include remediation links. Sigma provides a separate route for open or future requirements (raw lines 9–44, 46–63 and 110–134).

- [[source-stripe-connect-dashboard-managing-individual-accounts#November 2026 Connect Dashboard individual account management]] — The individual-account guide uses a shorter 540-day verification note.

### Inactive accounts and Issuing

For the documented capability restrictions and verification pause, the guide lists 180 days for European accounts with Stripe-hosted Dashboard access, 240 days for European accounts without it, and 540 days elsewhere. It counts a payout, payment, platform transfer to the account, top-up or hosted Dashboard login as activity. Filter by Country and Last active. For temporary inactivity, **Mark as active** resumes verification only when account details show the paused-review notice. The individual-account guide's shorter 540-day note concerns some verifications (review guide lines 71–96; individual account guide raw line 30).

> [!warning] Contradiction
> The review guide says to address an inactive account's nonzero balance before rejecting it via the Dashboard or API (review guide line 96). The separate [[source-stripe-api-account-reject#July 2026 Dahlia connected account rejection with nonzero balances|July 29 Dahlia Reject API release]] documents rejecting accounts with positive or negative balances without first zeroing them through the versioned endpoint (Dahlia changelog raw lines 9–25 and 71–78). The captures leave the overlap with the Dashboard workflow unresolved.

An independent Issuing rule requires all three conditions: no completed transactions on any issued card in 395 days, no payments or Treasury for platforms transactions in the same period, and a financial account balance of USD 9.99 or less. Stripe then disables the account's entire Issuing capability, declining its issued-card transactions while leaving other capabilities unaffected. The platform re-signs the terms to re-enable it. The guide's separate monitoring recommendation starts at 365 days without authorized Issuing transactions (raw lines 98–108).

- [[source-stripe-issuing-connect-inactive-accounts-management]] — November 2026 Stripe guide — Inactive connected accounts offboarding.

### Review evidence and appeal

Open **Actions required** on the account details page to inspect provided information and error codes. Platforms responsible for collecting updated requirements can view submitted identity documents only in the Dashboard and can submit information on behalf of the account. The **Rejected** tab shows rejection date and reason. Appeal only if the account's **Actions Required** list offers it, then use a remediation link or platform submission as available. The capture supplies no appeal result or general mapping from UI tabs to API enums (raw lines 136–157).

## Related Pages

- [[source-stripe-api-accounts-object#Requirements and field visibility]] — Account requirements field scope.
- [[source-stripe-api-account-reject#Dashboard and reversal routes]] — Separate rejection and reversal routes.
- [[source-stripe-connect-dashboard-managing-individual-accounts#November 2026 Connect Dashboard individual account management]] — Account details and the shorter inactivity note.
- [[source-stripe-connect-dashboard#Related Pages]] — Connect Dashboard navigation.

## Raw Sources

- [[raw/stripe-connect-dashboard-review-actionable-accounts-2026-11-07|Review and take action on connected accounts, captured 2026-11-07]]
