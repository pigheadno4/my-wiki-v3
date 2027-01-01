---
title: "November 2026 Connect Dashboard account owner change"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/dashboard/change-connected-account-owner"
raw_files:
  - "stripe-connect-dashboard-change-connected-account-owner-2026-12-29.md"
  - "stripe-connect-dashboard-change-connected-account-owner-2026-11-07.md"
tags: [stripe, connect, dashboard, account-ownership, verification]
---

## December 29, 2026 · Change the owner of a connected account

Only the current owner can transfer ownership of a full Stripe Dashboard account, while the platform administrator manages ownership for accounts without a Stripe-hosted Dashboard. An Express owner can transfer ownership, and the platform administrator can step in only if the platform bears loss liability and the owner is unreachable or has lost Dashboard access.

- Contact Stripe support when the full Dashboard owner is unreachable or lacks access, or when an Express fallback is needed and Stripe bears loss liability.
- Before an administrator transfers ownership, the platform must verify business information and both owners’ identities and emails, confirm the change with the connected account and document the new owner’s affiliation and authority. An email tied to a Stripe account created with SSO is ineligible. The platform bears transfer risk. After submission and 2FA, ownership changes immediately only if the new email identifies a Stripe account with existing access. Otherwise the invitation remains pending until accepted and can be canceled while pending.

On November 7, 2026, the status description said **Pending transfer** while cancellation instructions said **Transfer pending** (lines 34, 42). On December 29, 2026, both say **Transfer pending** (lines 43, 52). The revised eligibility table and grouped requirements retain the same authority, verification and email restrictions. The risk example changes from Stripe-Managed Risk to Managed Risk without changing the liability test (November 7 lines 11–23, December 29 lines 17–27).

Evidence — [[raw/stripe-connect-dashboard-change-connected-account-owner-2026-12-29|Change the owner of a connected account, December 29]] · Account eligibility, lines 17–19. Ownership transfer requirements, lines 23–27. Initiate an ownership transfer, lines 31–43. Cancel a pending ownership transfer, lines 47–52.

Related — [[stripe]] · [[stripe-connect-accounts]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect Dashboard account owner change

The November 7, 2026 [[stripe|Stripe]] guide describes ownership transfers for connected accounts. Authority depends on the account's Dashboard access and, for the Express fallback, which party bears loss liability (raw lines 9–13).

| Dashboard access | Who can act |
| --- | --- |
| Full Stripe Dashboard | The current owner. Contact Stripe Support if the owner is unreachable or no longer has Dashboard access. |
| Express Dashboard | The current owner. If that owner is unavailable, a platform administrator can act only where the platform bears loss liability. When Stripe bears liability, contact Stripe Support for assistance. |
| No Stripe-hosted Dashboard | The platform administrator manages account ownership. |

### Verification and transfer status

Before using the platform-admin flow, verify the business information, both owners' identities and email addresses, and documentation of the new owner's affiliation and authority. Confirm the change with the connected account. An email tied to a Stripe account created with SSO is ineligible, and the new owner must use another address (raw lines 15–19).

For the eligible Express or no-Dashboard account, use **Transfer account owner** on account details, enter the new email, accept the terms covering the platform's risk, submit the transfer and complete 2FA. An email associated with a Stripe account that already has access transfers ownership immediately. Otherwise Stripe sends an invitation and the transfer stays pending until accepted. If the email has no Stripe account, the invitation also includes account creation (raw lines 21–34).

The account details overflow menu or the badge next to the owner email can cancel a pending invitation. The capture supplies no expiry, completed-transfer reversal or observed ownership change (raw lines 36–42).

## Related Pages

- [[source-stripe-connect-accounts-v2-connected-account-configuration#Dashboard and KYC]] — Separate Dashboard and responsibility configuration.
- [[source-stripe-api-accounts#November 2026 Accounts v1 legacy Connect guide]] — Legacy Dashboard access choices.
- [Connect Dashboard](https://docs.stripe.com/connect/dashboard.md) — Account operations overview.

## Raw Sources

- [[raw/stripe-connect-dashboard-change-connected-account-owner-2026-12-29|December 29, 2026 · Change the owner of a connected account]]

- [[raw/stripe-connect-dashboard-change-connected-account-owner-2026-11-07|Connect Dashboard account owner change, captured 2026-11-07]]
