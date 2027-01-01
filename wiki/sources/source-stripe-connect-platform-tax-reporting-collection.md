---
title: "Non-US platform tax data collection"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-tax-reporting/collection"
raw_files:
  - "stripe-connect-platform-tax-reporting-collection-2026-12-29.md"
  - "stripe-connect-platform-tax-reporting-collection-2026-11-07.md"
tags: [stripe, connect, tax-reporting, private-preview]
---

## December 29, 2026 · Collection, validation and verification of tax reporting information (non-US)

Stripe’s non-US private-preview Tax Reporting Additional Verifications API lets platforms require extra tax information from connected accounts and restrict payouts or payments if requirements remain unmet. The December 29, 2026 guide documents Canadian BN9 verification and revises several countries’ entity fields and ID formats.

- Request early access to the preview. In the Accounts v1 create or update examples, set `additional_verifications[tax_reporting][requested]=true` with an action and enforcement settings. Set `requested=false` to remove the requirements. Stripe onboarding collects the information. `account.updated` signals a requirements change.
- Choose fields by country and business structure. Single-person entities use the representative’s personal tax details. All actions require the relevant fields. `collect` skips checks, `validate` checks format and `verify` also checks association with a person or company where supported. `attempt_verify` accepts verification-only failure but still requires valid formats.
- If requirements remain unmet, Stripe can disable payouts alone or both payouts and charges immediately, after a specified number of days or at a processing-volume threshold. The first configured limit to trigger applies. Thirty days and USD 300 are examples.

On November 7, 2026, the Canadian entity row listed BN9 and BN15 for collection and only BN15 for verification (lines 146–149). On December 29, 2026, Stripe documents verification of both. BN9 falls back to another business registry if the GST/HST check fails, so success alone does not establish GST/HST registration. BN15 uses only GST/HST records (lines 132–133, 185–188).

The December table reverses the November entity mappings of `company.tax_id` and `company.registration_number` for Cyprus and Romania, revises Germany’s entity IDs, changes Italy’s `company.fiscale_code` to `company.fiscal_code`, specifies nine-character Spanish NIFs and narrows the UK CRN’s shorter numeric format to 7–8 digits including leading zeros (November 7, lines 161–165, 201–203, 231–235, 285–289, 306–311, 319. December 29, lines 137, 149, 157, 173, 178–179, 183). The private-preview Accounts v1 workflow, action outcomes and enforcement rules remain the same (November 7, lines 9–120, 321–452. December 29, lines 9–120, 190–321).

Evidence — [[raw/stripe-connect-platform-tax-reporting-collection-2026-12-29|Collection, validation and verification of tax reporting information (non-US), December 29]] · December 29, 2026, lines 9–108 for preview access and Accounts v1 examples, 110–188 for country fields and Canadian registry checks, 190–246 for action outcomes and 248–321 for enforcement.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-platform-tax-reporting-collection-2026-12-29|December 29, 2026 · Collection, validation and verification of tax reporting information (non-US)]]

- [[raw/stripe-connect-platform-tax-reporting-collection-2026-11-07|Non-US tax reporting collection, validation and verification (2026-11-07)]]
