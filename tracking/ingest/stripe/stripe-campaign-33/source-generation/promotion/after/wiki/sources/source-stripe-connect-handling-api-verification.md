---
title: "November 2026 Connect API verification handling"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/handling-api-verification"
raw_files:
  - "stripe-connect-handling-api-verification-2026-11-07.md"
tags: [stripe, connect, verification]
---

## November 2026 Connect API verification handling

This [[stripe|Stripe]] guide covers verification for API-onboarding platforms. The platform collects KYC information and submits it through Accounts and Persons. Check `charges_enabled`, `payouts_enabled` and `requirements.currently_due`; use `current_deadline`, `disabled_reason` and the requirement-specific errors to determine follow-up. Listen for `account.updated`, plus `person.updated` when using Persons. Overdue requirements commonly affect payouts and can affect charges. Failed review can return a requirement to a due or alternative field array.

### Business URL and documents

For e-commerce connected accounts requesting `card_payments`, the guide specifies a working `business_profile.url`. If the account has no website for promoting or selling its products or accepting payment, it specifies a product description instead. Many URL errors can be resolved using a Dashboard remediation link or by updating the URL through Accounts. If the problem was fixed outside Stripe, the guide says to change the Account URL and immediately restore it to retrigger verification. Issues needing website access details or exemption attestations require supplemental information beyond the API.

For a due document, upload it using Files with the appropriate purpose, then attach the file ID to the appropriate Account or Person verification field. The guide rejects duplicate uploads after a failure and does not accept identity documents by email. It lists a color image at most 8,000 × 8,000 pixels and a maximum file size of 10 MB. Identity documents use JPG or PNG, while address or legal-entity documents can also use PDF. Submit all pages for legal-entity documents without password protection.

The attachment examples use v1 Account and Person endpoints and describe `verification.status=pending` after attachment. The confirmation section names `v2.core.account_person.updated` or `v2.core.account[identity].updated` for both successful completion and failed verification, with `code` and `description` on the error entry for failure. Keep that event wording scoped to the confirmation section of this guide.

### Person liveness and hosted Identity

Hosted and embedded onboarding cover variations of `proof_of_liveness`. For a Person document and matching selfie, a Stripe Identity VerificationSession can use `related_person` to associate the session with the connected account and Person. The separate hosted Identity document flow covers `person.verification.document` and excludes `person.verification.additional_document` and `company.verification.document`. The guide names `account.updated` for these Identity branches. These examples do not establish a general event-version mapping or show an observed verification outcome.

### Risk intervention requirements

Stripe risk reviews can add requirements that cannot be fulfilled with ordinary API field updates. The guide uses `<id>.<requirement_description>.<resolution_path>` with an `interv_` ID. A `challenge` requires the account holder, a `form` can allow the platform to answer on the account’s behalf, a `notice` requires a third party, `support` routes to Stripe support and `underwriting_case` routes to the underwriting Dashboard. Depending on the requirement, direct the account to Stripe-hosted or embedded onboarding or use the platform Dashboard for form-based responses. After submission the resolution path can become `support` and enter `pending_verification`, then resolve or generate a new currently due requirement. Check individual Capability requirements to isolate the impact.

## Related Pages

- [[source-stripe-api-accounts-object#Requirements and field visibility]]
- [[source-stripe-connect-api-onboarding#Person liveness]]
- [[source-stripe-connect-api-onboarding#Reverification, readiness and remediation]]
- [[source-stripe-connect-handle-verification-updates#November 2026 Connect verification updates]]
- [[source-stripe-connect-dashboard-remediation-links#November 2026 Connect Dashboard remediation links]]

- [[source-stripe-connect-testing#November 2026 Connect sandbox testing]] — Connect sandbox OAuth, verification outcomes, top-ups and payout fixtures.

- [[raw/stripe-connect-testing-verification-2026-11-07]] — Separate Connect testing verification route and selector.

## Raw Sources

- [[raw/stripe-connect-handling-api-verification-2026-11-07|Handle verification with the API]]
