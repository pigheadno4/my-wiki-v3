---
title: "November 2026 migration from Connect API onboarding"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/migrate-from-api-onboarding"
raw_files:
  - "stripe-connect-migrate-from-api-onboarding-2026-11-07.md"
tags: [stripe, connect, onboarding, migration]
---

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

- [[raw/stripe-connect-migrate-from-api-onboarding-2026-11-07|Migrate from Connect API onboarding]]
