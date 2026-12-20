---
title: "November 2026 Connect migration to Stripe"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/migrate-to-stripe"
raw_files:
  - "stripe-connect-migrate-to-stripe-2026-11-07.md"
tags: [stripe, connect, migration, onboarding]
---

## November 2026 Connect migration to Stripe

This [[stripe|Stripe]] guide covers migration of an existing multiparty payments business to Connect. Plan and communicate the migration, compare KYC held by the previous provider with Stripe’s requirements, and address account verification before activation. The guide recommends importing accounts in batches and setting a hard payment-data cutover after account onboarding. Request a PAN data import for payment and customer data after creating the connected accounts.

- [[source-stripe-get-started-data-migrations-export-file-formats#November 2026 Stripe migration export file formats]] — Export file layouts, field scope and retained data qualifications.

- [[source-stripe-get-started-data-migrations-map-payment-data#November 2026 payment data migration mapping]] — Dated migration mapping and evidence transfer scope.

- [[source-stripe-get-started-data-migrations-pan-import#November 2026 Stripe PAN data import]] — Stripe migration intake, transfer process and mapping scope.

### Account creation and acceptance

Create an Accounts v1 Account with controller properties for each business, add a representative Person and prefill known data. The fixture uses no hosted Dashboard and Stripe requirement collection and loss responsibility. It requests `card_payments` and `transfers`; these are sample settings. Keep the Account ID and collect outstanding `requirements.currently_due`.

The account holder confirms prefilled details and must accept Stripe’s terms before activation. When Stripe collects requirements, the account accepts through onboarding. When the platform collects requirements, the guide describes incorporating Stripe’s terms into the platform agreement and recording acceptance with the Accounts API. Hosted, embedded and API onboarding are distinct collection paths.

### Verify capabilities and remediate

The guide describes requested capabilities as `pending` during verification and `active` after successful verification. Later checks can move a capability out of `active`. Review capabilities through the Account, the Capabilities API or `account.updated`. Check both `charges_enabled` and `payouts_enabled` for general readiness, along with requirements. The sample aggregation labels are application display logic.

When due fields remain at `current_deadline`, they move into `past_due` and the associated functionality is disabled. The guide offers API corrections for ordinary requirements and hosted or embedded onboarding for remediation. Stripe risk reviews cannot be answered through the API. It lists eligible embedded, hosted, remediation-link and Dashboard paths for those reviews.

Embedded Stripe user authentication defaults on. Supported account configurations such as Custom can disable it via `disable_stripe_user_authentication`. For those configurations the guide states the platform is liable if the connected account cannot repay its negative balance, and recommends two-factor authentication or equivalent protection. The capture gives no PAN import specification, rollback procedure or completed migration result.

## Related Pages

- [[source-stripe-api-accounts#Related Pages]]
- [[source-stripe-subscriptions-migration#Related Pages]]
- [[source-stripe-connect-api-onboarding#November 2026 Connect API onboarding]]
- [[source-stripe-connect-handling-api-verification#November 2026 Connect API verification handling]]

## Raw Sources

- [[raw/stripe-connect-migrate-to-stripe-2026-11-07|Migrating accounts to Stripe]]
