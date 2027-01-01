---
title: "November 2026 Connect tax forms missing information"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/identify-forms-missing-information"
raw_files:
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

## Related Pages

- [[stripe-tax-reporting-forms#Related routes]]
- [[source-stripe-connect-calculation-methods#Related Pages]]
- [[source-stripe-connect-file-tax-forms#Readiness and overrides]]
- [[source-stripe-connect-get-started-tax-reporting#Dashboard status and follow-up]]
- [[source-stripe-connect-additional-verifications#Access and separate workflows]]
- [[source-stripe-connect-handling-api-verification#November 2026 Connect API verification handling]]

## Raw Sources

- [[raw/stripe-connect-identify-forms-missing-information-2026-11-07|Remediate missing tax information]]
