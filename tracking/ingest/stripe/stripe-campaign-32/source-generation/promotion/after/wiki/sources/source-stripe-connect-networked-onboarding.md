---
title: "Stripe Connect networked onboarding"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/networked-onboarding"
raw_files:
  - "stripe-connect-networked-onboarding-2026-11-07.md"
tags: [stripe, connect, onboarding]
---

## November 2026 Connect networked onboarding

The November 7, 2026 Connect guide describes reusing verified legal-entity information when an authenticated owner creates a connected account. An eligible owner can select a prior account or start from scratch. When several eligible accounts share the same legal entity, only the one created first appears. Networked onboarding is enabled by default and configurable in the Dashboard. Disabling it affects new account creation. Existing accounts with shared information retain their relationships.

### Eligibility and country

Stripe must collect requirements (`controller.requirement_collection=stripe`) and the owner must authenticate through Stripe-hosted or user-authenticated embedded onboarding. For accounts created through the API, the platform must use API version `2019-02-19` or later. Older API versions create a representative automatically, which disqualifies the account from sharing a legal entity. The guide excludes API-based onboarding itself and unauthenticated embedded onboarding (`disable_stripe_user_authentication=true`). Prefilling `country` limits reuse to legal entities based in that country.

- [[source-stripe-connect-design-an-integration#November 2026 Connect onboarding surfaces and eligibility]] — Connect hosted, embedded, networked and API onboarding surfaces and eligibility.

### Field propagation and prefill precedence

- **Synchronized**. `business_type`, `country`, `company` and `individual` are copied at onboarding and remain synchronized across accounts with the same legal entity. A populated source value overrides platform prefill. Updating a synchronized field on one account updates it on the others.
- **Copied during initial onboarding**. `external_accounts`, `business_profile`, `settings.payments.statement_descriptor`, `settings.card_payments.statement_descriptor_prefix` and `settings.branding` are copied once. Platform prefill overrides the source for these fields. Later updates stay on the account where they were made.

The guide establishes these documentation rules for selection and field sharing. It contains no observed account selection, copied payload, or synchronization result or timing.

## Related Pages

- [[stripe|Stripe]]
- [[source-stripe-connect-build-full-embedded-integration#Account Sessions, components and onboarding|Embedded integration onboarding and Account Sessions]]
- [[source-stripe-api-account-sessions-object#Client secret and component permissions|Account Session component permissions and authentication]]

## Raw Sources

- [[raw/stripe-connect-networked-onboarding-2026-11-07|Networked onboarding (November 2026 capture)]]
