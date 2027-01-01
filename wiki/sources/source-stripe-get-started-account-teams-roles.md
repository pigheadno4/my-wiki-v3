---
title: "Stripe Account User Roles"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/teams/roles"
raw_files:
  - "stripe-get-started-account-teams-roles-2026-12-29.md"
  - "stripe-get-started-account-teams-roles-2026-11-07.md"
tags: [stripe, dashboard, team-access, roles, sso]
---

## December 29, 2026 · User roles

Stripe team members receive the combined permissions of every role you assign. Check for unintended authority, especially when granting access to payouts, identity documents or team invitations.

- For Connect, Transfer Analysts can send payouts to bank accounts or debit cards already attached to the platform account. They cannot add or edit bank accounts or change payout schedules. The account must require two-step authentication for non-Administrators with this role to transfer funds.
- Identity View Only can see sensitive and non-sensitive verification data for Identity users, excluding connected-account verifications. General View Only excludes sensitive verification data. Terminal Operator can accept and view in-person payments through the Terminal mobile app but cannot issue refunds or access the Dashboard.

On November 7, 2026, Transfer Analyst excluded external-bank payouts. On December 29, 2026, the guide permits payouts to bank accounts or debit cards already attached to the platform account. The transfer authentication requirement and restrictions on bank details and payout schedules remain unchanged (both captures, lines 148–150 and 193–224). December specifies verification data visibility for both view-only roles and adds Terminal Operator alongside the existing Terminal Specialist (November lines 407–446, 721–743 and 795–841, December lines 407–447, 722–744 and 796–865).

Evidence — [[raw/stripe-get-started-account-teams-roles-2026-12-29|User roles, December 29]] · December 29, 2026, User roles lines 5–9, Admin roles lines 54–58 and 98–146, Transfer Analyst lines 193–224, Identity View Only lines 429–447, View Only lines 798–826 and Terminal Operator lines 846–863.

Related — [[stripe]] · [[stripe-team-access]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe account user roles

The November 7 catalog lists Stripe Dashboard account team roles, their SSO IDs where supplied, and examples of permitted and excluded actions. Assigning multiple roles grants the combined permissions of each. Consider the resulting authority across assignments (raw lines 5–9).

### Administrator, IAM and account owner

- **Administrator** (`admin`) can manage team members, API keys and many payment and account operations. The catalog excludes deleting the default bank account and changing the account owner (raw lines 11–52).
- **IAM Administrator** (`iam_admin`) manages access and may remove even Administrators and Super Administrators. The guide excludes assigning either of those roles and excludes payment operations and API key administration (raw lines 54–96).
- **Super Administrator** (`super_admin`) can assign that role to other users and add accounts to an organization when the user is a Super Administrator in both the accounts and organization. The catalog excludes deleting the default bank account. Its standalone owner-change line and its explicit exclusions both say only the owner can transfer ownership. The single **Account Owner** can close the account. The separate Okta setup note addresses changing the default bank account in its own scope. See [[source-stripe-get-started-account-sso-okta#Account and organization roles]] (raw lines 98–146).

### Product, payment and environment boundaries

| Role or family | Scope shown in the catalog |
| --- | --- |
| Connect | Connect Onboarding Analyst (`connect_onboarding_analyst`) can work on connected-account identity and capabilities, with payment and bank-detail changes excluded. The account must require 2FA for non-Administrators with the Transfer Analyst role (`transfer_analyst`) to transfer funds. Its permissions list includes transferring balances to connected accounts and reversing transfers. External-bank payouts are excluded. Connect Pricing Analyst (`connect_pricing_analyst`) manages pricing and Platform growth studio without fund movement (raw lines 148–235 and 280–310). |
| Connect Risk Analyst | The overview limits platform work to viewing and editing connected accounts and their capabilities. The detailed list also includes rejecting connected accounts, pausing their payments or payouts, events and logs, and Radar rules and settings access (raw lines 237–278). |
| Developer | `developer` can create secret keys that grant access to nearly all API resources. The guide excludes inviting, editing and removing team members and changing ownership (raw lines 312–356). |
| Sandbox | `sandbox_admin` has administrator privileges across sandboxes. `sandbox_user` can create and administer sandboxes they created and cannot access sandboxes with **All team members** or **Developer** access. Neither role includes live access (raw lines 358–405). |
| Identity | Product-gated `identity_analyst` can create, review, cancel and redact verification records within its scope. The exclusions cover connected-account verifications. `identity_view_only` can view verification data but cannot perform review or mutations (raw lines 407–446). |
| Payment and support | The catalog differentiates dispute resolution, refunds, credit notes, support communications, data migration and the Support Associate and Support Specialist product permissions. For example, Refund Analyst can issue refunds and invoice credit notes and cannot create payments or resolve disputes (raw lines 448–719). |
| Terminal, tax and reporting | Terminal Specialist manages devices, locations, hardware and deployments, with payment access excluded. Tax Analyst is gated to 1099 users. View Only can export payments, customers and products and work with financial reports. Accountant has scoped Revenue Recognition settings and accounting work (raw lines 721–885). |
| Other specialists | Top-up Specialist is scoped to top-ups with balance and payout visibility. Financial Connections Specialist works in Financial Connections, including account disconnection. Data Engineer is scoped to Data Pipeline (raw lines 887–945). |

The account catalog provides example permissions and role identifiers. Its separate companion guides document organization inheritance, assignment, and SSO role transport.

## Related Pages

- [[stripe]]
- [[source-stripe-dashboard-basics#Organization and account scope]]
- [[source-stripe-get-started-account-orgs-team#November 2026 Stripe organization team access]]
- [[source-stripe-get-started-account-teams#November 2026 Stripe account team access]]
- [[source-stripe-get-started-account-teams-custom-roles#November 2026 custom roles private preview]]
- [[source-stripe-get-started-account-sso-google-workspace#Roles and enforcement]]

## Raw Sources

- [[raw/stripe-get-started-account-teams-roles-2026-12-29|December 29, 2026 · User roles]]

- [[raw/stripe-get-started-account-teams-roles-2026-11-07|November 2026 user roles catalog]]
