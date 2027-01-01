---
title: "Stripe Account Team Access"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/teams"
raw_files:
  - "stripe-get-started-account-teams-2026-12-29.md"
  - "stripe-get-started-account-teams-2026-11-07.md"
tags: [stripe, dashboard, team-access, notifications]
---

## December 29, 2026 · Start a team

Review the past 180 days of Stripe account team activity in Dashboard Security history. Use the `Activity Logs API` to retrieve security events programmatically.

- In Dashboard **Team > Add member**, enter email addresses separated by spaces or commas. You can give a batch the same roles and access. Review each role’s actions, grant the lowest permissions needed, then review the account assignments and click **Send invites**.
- Invitations expire after 10 days. Once a member accepts, edit their roles from the Team overflow menu. Each member configures their own email notifications under **Communication preferences**.

On 2026-11-07, the guide directed readers to Dashboard Security history for the past 180 days of team activity (line 9). On 2026-12-29, it retained that guidance and added the `Activity Logs API` for programmatic retrieval of security events (line 9). Invitation, role and notification instructions were unchanged (both captures, lines 11–53).

Evidence — [[raw/stripe-get-started-account-teams-2026-12-29|Start a team, December 29]] · Start a team, lines 9–21. Mention team members and Receive email notifications, lines 23–53.

Related — [[stripe]] · [[stripe-team-access]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe account team access

View the past 180 days of account team-member activity in Dashboard **Security history**. Under **Team > Add member**, enter one or more addresses separated by spaces or commas, choose roles and account access, review the configuration, then send the invitations. A batch can receive the same roles and access. A member can hold multiple roles in one account. The guide recommends granting the lowest permissions needed (raw lines 9–17).

Account invitations expire after 10 days. After a member accepts, edit their roles from their Team entry's overflow menu. For organization-wide or inherited roles, see the separate [[source-stripe-get-started-account-orgs-team#November 2026 Stripe organization team access|organization team guide]] (raw lines 19–21 and 55–59).

### Team email and payment notes

Mention a team member in a payment note to send them an email with the note and a link to that payment. Configure account events under personal **Communication preferences**. Each teammate chooses their own settings. Examples include successful payments, connected-account application fees, disputes, elevated risk, mentions, incorrect invoice payment amounts and webhook delivery failures. The full list is in Communication preferences (raw lines 23–39).

The guide also points to Stripe Workflows for automating conditional multi-step team email in the Dashboard. The linked setup and use cases cover the implementation separately (raw lines 41–53).

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-account-checklist#November 2026 Stripe account checklist]]
- [[source-stripe-get-started-account-orgs-team#November 2026 Stripe organization team access]]
- [[source-stripe-get-started-account-sso#November 2026 Stripe account single sign-on]]

## Raw Sources

- [[raw/stripe-get-started-account-teams-2026-12-29|December 29, 2026 · Start a team]]

- [[raw/stripe-get-started-account-teams-2026-11-07|November 2026 account team access guide]]
