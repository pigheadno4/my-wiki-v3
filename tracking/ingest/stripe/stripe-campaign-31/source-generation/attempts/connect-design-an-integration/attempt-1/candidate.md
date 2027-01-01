---
title: "November 2026 Connect integration design"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/design-an-integration"
raw_files:
  - "stripe-connect-design-an-integration-2026-11-07.md"
tags: [stripe, connect, accounts-v1, onboarding, managed-risk]
---

## November 2026 Connect integration design

The November 7, 2026 [[stripe|Stripe]] design guide applies to existing Connect platforms on Accounts v1. It routes new users to Accounts v2 and asks an existing platform to sign in and finish onboarding before starting in a sandbox. The design tool compares onboarding, Dashboard access, charge type, fees, payouts and loss responsibility. Selecting options changes displayed steps. It does not configure the platform, and the prompt generator supports only the Stripe-hosted Dashboard and hosted onboarding (raw lines 5–19 and 308–312).

### Onboarding and Dashboard choices

Hosted redirects to a co-branded Stripe page. Embedded keeps users in a themeable component. API onboarding requires the platform to maintain verification and payout account collection and review its requirements at least every six months. The embedded demo calls out a production example for Custom users without Stripe Dashboard access. It does not establish authentication behavior for other configurations (raw lines 23–74).

The guide compares full, Express and platform-managed Dashboard options and says the selection is immutable on the Account. Changing it requires a new Account. For accounts with no Stripe-hosted Dashboard and Stripe liability for negative balances, use embedded self-service updates. The guide excludes `account_update` Account Links for those accounts (raw lines 76–128).

### Charges, payouts and managed risk

Direct charges are made on the connected account. Destination charges immediately transfer some or all funds from a platform charge, while separate charges and transfers decouple the charge and transfer. The guide says disallowed cross-border paths error and warns that separate transfers need enough available platform balance. For self-built onboarding, attach a bank account or debit card as an external account. Payouts are blocked without a verified external account in that branch (raw lines 130–164 and 241–253).

Platform loss liability involves monitoring and remediating risk. Where Stripe is responsible for negative balances the guide calls for onboarding, account management and Notification banner components. The Accounts v1 guide's Express Dashboard plus Stripe-loss combination is public preview and requires `2026-10-28.preview` in the SDK configuration for creating connected accounts. The generic generated code and prompt use a generally available version and require replacing that value for this combination. The snapshot shows no configuration result (raw lines 255–302 and 308–312).

## Related Pages

- [[source-stripe-api-accounts#November 2026 Accounts v1 legacy Connect guide]] — Existing Accounts v1 scope and legacy type distinctions.
- [[source-stripe-api-account-links-create#Required fields and update eligibility]] — Account Link eligibility and request fields.
- [[stripe-connect-transfers#Related routes]] and [[source-stripe-connect-charges#Direct and indirect charges]] — Charge and transfer choices.

## Raw Sources

- [[raw/stripe-connect-design-an-integration-2026-11-07|Advanced Connect integration design using Accounts v1, captured 2026-11-07]]
