---
title: "Non-US platform tax data collection"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-tax-reporting/collection"
raw_files:
  - "stripe-connect-platform-tax-reporting-collection-2026-11-07.md"
tags: [stripe, connect, tax-reporting, private-preview]
---

## November 2026 non-US platform tax data collection

The November 7, 2026 [[stripe|Stripe]] guide describes the non-US private-preview Tax Reporting Additional Verifications workflow. The Accounts v1 Create and Update examples set `additional_verifications[tax_reporting][requested]=true` with an `action` and enforcement settings. Set `requested=false` to remove the requirements. Existing onboarding presents the additional information, and the hosted Account Link example uses `type=account_onboarding` with `collection_options[fields]=eventually_due`. `account.updated` reports a change in account requirements. The guide describes unsatisfied fields as `currently_due` or `past_due`, with `pending_verification` where applicable. Its sample response does not define a required sequence among those states. See [Account, Account Link and event examples](../../raw/stripe-connect-platform-tax-reporting-collection-2026-11-07.md#L13-L108).

### Required fields and actions

Business country and single-person-entity status determine the fields. The listed individuals, sole proprietorships and single-member LLCs use the representative’s personal tax details. In the Canadian company example the guide collects BN9/BN15, name and address, while its country table lists verification for BN15. Use the [country and business structure table](../../raw/stripe-connect-platform-tax-reporting-collection-2026-11-07.md#L110-L319) for other required fields, formats and verification coverage.

- `collect` requires all fields without format validation or identity verification.
- `validate` requires correct formats. A format failure leaves the requirement unsatisfied.
- `verify` adds association with a person or company where verification applies. A format or verification failure leaves the requirement unsatisfied.
- `attempt_verify` also tries verification where applicable. A format failure leaves the requirement unsatisfied, while a verification-only failure still satisfies it.

See [action definitions](../../raw/stripe-connect-platform-tax-reporting-collection-2026-11-07.md#L321-L377).

### Enforcement

Configure immediate, elapsed-time or USD-volume enforcement. When multiple limits are configured, each can trigger independently and the first to trigger enforces the action. The action disables payouts alone or payouts and payments until the requirements are satisfied. Thirty days and USD 300 are examples. See [thresholds and actions](../../raw/stripe-connect-platform-tax-reporting-collection-2026-11-07.md#L379-L452). The guide provides no Accounts v2 parity, observed account state or preview admission result.

## Related Pages

- [[source-stripe-connect-platform-tax-reporting#November 2026 non-US platform tax reporting overview|Non-US preview scope]]
- [[source-stripe-connect-additional-verifications#Access and separate workflows|Connect Additional Verifications workflows]]
- [[stripe-tax-reporting-forms#Related routes|Separate Stripe tax reporting routes]]

## Raw Sources

- [[raw/stripe-connect-platform-tax-reporting-collection-2026-11-07|Non-US tax reporting collection, validation and verification (2026-11-07)]]
