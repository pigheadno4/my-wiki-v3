---
title: "November 2026 migration from Connect API onboarding"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/migrate-from-api-onboarding"
raw_files:
  - "stripe-connect-migrate-from-api-onboarding-2026-12-29.md"
  - "stripe-connect-migrate-from-api-onboarding-2026-11-07.md"
tags: [stripe, connect, onboarding, migration]
---

## December 29, 2026 · Migrate your onboarding and requirement update flows to Stripe-hosted or embedded onboarding

Connect platforms can replace all or part of their API-based onboarding and requirement-update flows with Stripe-hosted forms or embedded components that reflect current requirements. Platforms must still maintain any requirements they collect through their own API flows.

- For hosted onboarding, upload the icon and logo in Onboarding experience even if already added. Generate a single-use, account-specific Account Link for outstanding requirements or all accessible information. Hosted onboarding cannot prevent users from editing prefilled information.
- For embedded initial onboarding, configure external account collection when creating the Account Session. Set collection options and custom policy links when mounting Account onboarding. Use `only` or `exclude` with Account onboarding or Account management for selective collection. Account management cannot handle risk verifications. The notification banner requires completed initial onboarding and outstanding requirements. It supports eventual and future collection choices but cannot filter individual requirements.

On 2026-11-07, the guide offered Copy platform branding as an alternative for the hosted form and grouped embedded options under Account Session creation (lines 25–26, 66–70, 94–100). On 2026-12-29, it instructs platforms to upload the icon and logo again, describes the switch as applying to new connected accounts and separates external account collection at session creation from component options at mount time (lines 25–26, 66–69, 93–98). The customized flow now says to exclude requirements instead of components and explicitly allows eventual and future collection choices for the banner while retaining the ban on individual filters (2026-11-07 lines 56, 96, 101 and 2026-12-29 lines 56, 95, 99).

Evidence — [[raw/stripe-connect-migrate-from-api-onboarding-2026-12-29|Migrate your onboarding and requirement update flows to Stripe-hosted or embedded onboarding, December 29]] · Stripe-hosted onboarding, lines 21–35. Embedded onboarding, lines 54–73 and 79–102. Combined onboarding types, lines 106–108.

Related — [[stripe]] · [[stripe-connect-onboarding]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 migration from Connect API onboarding

This [[stripe|Stripe]] guide addresses platforms already using API-based onboarding. It covers moving initial onboarding and requirement-update flows to Stripe-hosted, embedded or combined collection. Hosted and embedded collection present updated and localized requirements. The platform maintains requirements that remain in its own API flow.

### Hosted replacement

Configure branding in the platform Dashboard. Replace the custom initial and updated-requirement flows with a single-use, account-specific Account Link. Configure return and refresh destinations and choose whether to include eventual or future requirements. Hosted links can collect outstanding requirements or allow editing all accessible information. The hosted flow cannot prevent the account holder from changing prefilled fields. Retire API flows that no longer serve any requirement.

### Embedded replacement

Create an Account Session and mount Account onboarding for initial collection. Choose the appropriate component for ongoing requirements.

| Component | Scope in the migration guide |
| --- | --- |
| Account onboarding | Collects outstanding requirements. Includes currently due requirements by default in the described standard flow, with eventual and future collection options. Use this component for initial onboarding. |
| Account management | Updates wider account information, including outstanding requirements. It does not handle responses to risk verifications. |
| Notification banner | Available after initial onboarding and renders only with outstanding requirements. It can prompt for updated requirements or risk verifications and does not offer `only` or `exclude` controls. |

### Partial and combined migration

Use `only` to delegate selected requirements to Account onboarding or Account management while the API flow handles others. Use `exclude` to keep the user from editing specified prefilled information through the component. The guide illustrates deferring external-account collection by disabling it during initial onboarding, then enabling it and using `only` to collect the external account after the first transaction.

A combined migration can use hosted or partial embedded onboarding for some requirements and keep API collection for the rest. Continue maintaining the API-managed fields as requirements change. The capture supplies no observed migration or account outcome.

## Related Pages

- [[source-stripe-connect-api-onboarding#November 2026 Connect API onboarding]]
- [[source-stripe-connect-build-full-embedded-integration#Account Sessions, components and onboarding]]
- [[source-stripe-api-account-links-create#Redirect handling]]
- [[source-stripe-connect-hosted-onboarding#November 2026 Stripe-hosted Connect onboarding]]
- [[source-stripe-connect-embedded-onboarding#November 2026 embedded Connect onboarding]]

## Raw Sources

- [[raw/stripe-connect-migrate-from-api-onboarding-2026-12-29|December 29, 2026 · Migrate your onboarding and requirement update flows to Stripe-hosted or embedded onboarding]]

- [[raw/stripe-connect-migrate-from-api-onboarding-2026-11-07|Migrate from Connect API onboarding]]
