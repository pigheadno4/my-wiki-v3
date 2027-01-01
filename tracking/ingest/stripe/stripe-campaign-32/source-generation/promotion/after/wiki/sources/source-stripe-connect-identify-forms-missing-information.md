---
title: "November 2026 Connect tax forms missing information"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/identify-forms-missing-information"
raw_files:
  - "stripe-connect-required-verification-information-taxes-2026-11-07.md"
  - "stripe-connect-identify-forms-missing-information-2026-11-07.md"
tags: [stripe, connect, tax-reporting]
---

## November 2026 Connect tax forms missing information

This [[stripe|Stripe]] Connect guide covers 1099 forms missing payee information or showing a name and TIN mismatch. Check **Payee details** and the **Needs attention** filters for missing name, TIN or address components and for mismatch. Forms that appear below a federal threshold can still be `Ready` or `Needs attention` due to grouped TINs or a state filing threshold.

### Mismatch and grouping

Check the legal name, TIN type and digits. Stripe removes nondigits for IRS TIN verification, so an extra or missing hyphen alone does not explain an IRS mismatch. Differently formatted values can nevertheless affect grouping for filing thresholds. The guide says to confirm that affected accounts are the same legal entity, normalize formatting by CSV when appropriate, wait for recalculation and recheck the group and statuses. Filing-requirement overrides change submission treatment without correcting the mismatched name or TIN.

### Correct the Account or the form

- An Accounts API update adds missing information to the connected Account. The guide says the information appears on the form within 24–36 hours and the form transitions to `Ready`.
- CSV import applies to the current year’s form only. It does not update the Account or its connected-account details view. Importing all required information moves the form to `Ready` in the described workflow.
- The Dashboard Tax Form Editor is another route for updating a few forms.

### Stripe collection and payouts

The guide describes Stripe-built e-delivery outreach for eligible connected account owners through configured embedded components or the Express Dashboard. Adding the 1099 capability makes name, address and TIN required. In this capability branch, an account with more than USD 600 in lifetime volume can have payouts paused until Stripe has the required name, address and verified TIN. That figure describes the collection and payout condition.

Stripe says it detects and emails accounts with `currently_due` requirements when they have Express Dashboard or embedded access and Stripe collects requirements. The guide directs other accounts without Stripe Dashboard access, including Custom, to the platform’s account-requirements flow. It also describes a separate private-preview Additional Verifications option for more flexible TIN and address requirement enforcement and payout timing.

#### November 2026 Connect 1099 verification and payout eligibility

The November 7, 2026 required-verification capture covers US federal Connect 1099-K, 1099-MISC and 1099-NEC. With any 1099 capability turned on, the guide says payouts become disabled if the required information has not been collected and verified by USD 600 in charges. In the same discussion of missing verification, the guide says applying the capability to an existing account with USD 600 or more in charges immediately disables payouts. This describes capability verification and payout eligibility. [Verification raw lines 5–15.](../../raw/stripe-connect-required-verification-information-taxes-2026-11-07.md#L5-L15)

> [!warning] Payout threshold wording
> The separate missing-information capture ties paused payouts to more than USD 600 in lifetime volume when the connected account lacks name, address and a verified TIN. The verification capture gives USD 600 in charges and USD 600 or more for the existing-account branch. These descriptions leave the exact boundary and its applicability unresolved across the two flows. Form filing thresholds are documented separately. [Verification raw line 11](../../raw/stripe-connect-required-verification-information-taxes-2026-11-07.md#L11) and [remediation raw lines 85–91.](../../raw/stripe-connect-identify-forms-missing-information-2026-11-07.md#L85-L91)

The guide defines a single-person entity (SPE) as an individual, or a company structured as `sole_proprietorship` or `single_member_llc`. For an SPE with a US-based representative, supply `individual.first_name`, `individual.last_name`, `individual.id_number` and `individual.address`. For an SPE with a non-US representative or the company branch, use `company.name`, `company.tax_id` and `company.address`. Both address paths need `line1`, `postal_code`, `city` and `state`. The same fields apply when updating the Account directly in Stripe for 1099 filing without turning on the capability. The capture supplies no observed validation, filing or payout result. [Verification raw lines 13–51.](../../raw/stripe-connect-required-verification-information-taxes-2026-11-07.md#L13-L51)

## Related Pages

- [[stripe-tax-reporting-forms#Related routes]]
- [[source-stripe-connect-calculation-methods#Related Pages]]
- [[source-stripe-connect-file-tax-forms#Readiness and overrides]]
- [[source-stripe-connect-get-started-tax-reporting#Dashboard status and follow-up]]
- [[source-stripe-connect-additional-verifications#Access and separate workflows]]
- [[source-stripe-connect-handling-api-verification#November 2026 Connect API verification handling]]

## Raw Sources

- [[raw/stripe-connect-identify-forms-missing-information-2026-11-07|Remediate missing tax information]]
- [[raw/stripe-connect-required-verification-information-taxes-2026-11-07|Connect 1099 capability verification requirements captured 2026-11-07]]
