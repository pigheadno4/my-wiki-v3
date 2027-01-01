---
title: "November 2026 Connect integration design"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/design-an-integration"
raw_files:
  - "stripe-connect-design-an-integration-2026-12-29.md"
  - "stripe-connect-onboarding-2026-11-07.md"
  - "stripe-connect-design-an-integration-2026-11-07.md"
tags: [stripe, connect, accounts-v1, onboarding, managed-risk]
---

## December 29, 2026 · Design an advanced Connect integration using the Accounts v1 API

Existing Accounts v1 Connect platforms can use the guide to choose onboarding, Dashboard access, charge type, fees, payouts and negative balance responsibility. Selections change the displayed integration steps without configuring the platform.

- For destination charges, the platform and connected account must be in the same region unless the platform qualifies for Connect cross-border payouts or sets the connected account as settlement merchant with `on_behalf_of`. For separate charges and transfers, only the cross-border payout eligibility exception is documented. Disallowed transfers return an error.
- Dashboard type is permanent for each `Account`. When Stripe bears negative balance liability, integrate embedded onboarding, account management and the notification banner.

On November 7, 2026, the destination charge rule listed only Connect cross-border payout eligibility as an exception to the same-region requirement. On December 29, 2026, it also names `on_behalf_of` with the connected account as settlement merchant. The separate charges and transfers rule stayed the same (both captures, lines 154 and 164). The November 7 Express Dashboard and Stripe liability warning required `2026-10-28.preview` for account creation and replacement of the generated generally available version (lines 282–286). December 29 omits that warning but retains the embedded component requirements (lines 280–286, previously 292–298). The omission does not establish general availability or a replacement SDK version.

Evidence — [[raw/stripe-connect-design-an-integration-2026-12-29|Design an advanced Connect integration using the Accounts v1 API, December 29]] · Accounts v2 API integrations and sandbox prerequisites, lines 9–13. Dashboard restrictions, lines 124–128. Accept a payment, lines 142–164. Responsibility for negative balances, lines 255–290. Integration steps for your selections, lines 296–300.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect integration design

The November 7, 2026 [[stripe|Stripe]] design guide applies to existing Connect platforms on Accounts v1. It routes new users to Accounts v2 and asks an existing platform to sign in and finish onboarding before starting in a sandbox. The design tool compares onboarding, Dashboard access, charge type, fees, payouts and loss responsibility. Selecting options changes displayed steps. It does not configure the platform, and the prompt generator supports only the Stripe-hosted Dashboard and hosted onboarding (raw lines 5–19 and 308–312).

### Onboarding and Dashboard choices

Hosted redirects to a co-branded Stripe page. Embedded keeps users in a themeable component. API onboarding requires the platform to maintain verification and payout account collection and review its requirements at least every six months. The embedded demo calls out a production example for Custom users without Stripe Dashboard access. It does not establish authentication behavior for other configurations (raw lines 23–74).

The guide compares full, Express and platform-managed Dashboard options and says the selection is immutable on the Account. Changing it requires a new Account. For accounts with no Stripe-hosted Dashboard and Stripe liability for negative balances, use embedded self-service updates. The guide excludes `account_update` Account Links for those accounts (raw lines 76–128).

#### November 2026 Connect onboarding surfaces and eligibility

The November 7, 2026 onboarding comparison recommends hosted or embedded onboarding. The matrix says both handle applicable new compliance requirements immediately, support new countries without integration changes, and support networked onboarding. Hosted has limited platform branding and flow control. Embedded remains in the application and is themeable, with limited control over flow logic. An API-built flow gives the platform control over the UI and flow and requires integration changes for new compliance requirements. The matrix excludes API onboarding from adding countries without integration changes and from networked onboarding. See [the comparison matrix](../../raw/stripe-connect-onboarding-2026-11-07.md#L15-L25).

The hosted description uses Accounts v2 and the embedded description names the Accounts API without specifying a version. Both describe localization for supported countries, uploads, data validation including real-time verification where possible, and editing previously submitted details or business type. Eligible account owners can reuse certain information through networked onboarding. See [[source-stripe-connect-networked-onboarding#Eligibility and country|Networked onboarding eligibility]] and [the hosted and embedded descriptions](../../raw/stripe-connect-onboarding-2026-11-07.md#L27-L49).

The API-built description uses Accounts v2 and assigns the platform ownership of account interactions, required information, identity verification, localization, and country-specific error handling. Review and update onboarding requirements at least every six months. See [API onboarding scope](../../raw/stripe-connect-onboarding-2026-11-07.md#L51-L57). The comparison describes integration choices and supplies no concrete verification or payout-readiness result.

- [[source-stripe-connect-hosted-onboarding#November 2026 Stripe-hosted Connect onboarding|Separate Accounts v1 hosted onboarding guide]]
- [[source-stripe-connect-embedded-onboarding#November 2026 embedded Connect onboarding|Separate embedded onboarding guide and Account Session scope]]
- [[source-stripe-connect-api-onboarding#November 2026 Connect API onboarding|Separate Accounts v1 API onboarding guide]]

### Charges, payouts and managed risk

Direct charges are made on the connected account. Destination charges immediately transfer some or all funds from a platform charge, while separate charges and transfers decouple the charge and transfer. The guide says disallowed cross-border paths error and warns that separate transfers need enough available platform balance. For self-built onboarding, attach a bank account or debit card as an external account. Payouts are blocked without a verified external account in that branch (raw lines 130–164 and 241–253).

Platform loss liability involves monitoring and remediating risk. Where Stripe is responsible for negative balances the guide calls for onboarding, account management and Notification banner components. The Accounts v1 guide's Express Dashboard plus Stripe-loss combination is public preview and requires `2026-10-28.preview` in the SDK configuration for creating connected accounts. The generic generated code and prompt use a generally available version and require replacing that value for this combination. The snapshot shows no configuration result (raw lines 255–302 and 308–312).

- [[source-stripe-connect-risk-management-api-managed-risk#November 2026 API integration for Connect Managed Risk]] — Connect Managed Risk API integration, preview and intervention responsibilities.

## Related Pages

- [[source-stripe-api-accounts#November 2026 Accounts v1 legacy Connect guide]] — Existing Accounts v1 scope and legacy type distinctions.
- [[source-stripe-api-account-links-create#Required fields and update eligibility]] — Account Link eligibility and request fields.
- [[stripe-connect-transfers#Related routes]] and [[source-stripe-connect-charges#Direct and indirect charges]] — Charge and transfer choices.

## Raw Sources

- [[raw/stripe-connect-design-an-integration-2026-12-29|December 29, 2026 · Design an advanced Connect integration using the Accounts v1 API]]

- [[raw/stripe-connect-design-an-integration-2026-11-07|Advanced Connect integration design using Accounts v1, captured 2026-11-07]]
- [[raw/stripe-connect-onboarding-2026-11-07|Connect onboarding configuration comparison (2026-11-07)]]
