<!-- Source URL: https://docs.stripe.com/connect/identify-forms-missing-information -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Remediate missing tax information

Learn how to find and correct forms with missing information.

Stripe automatically identifies forms that are above the IRS or state filing thresholds. In addition to the totals, a 1099 form also needs to have the name, address, and TIN of the connected account on the form to be ready for filing.

If a form is above the threshold (has a filing obligation) and has the **name**, **address**, and **TIN** on the form, Stripe labels the form `Ready`.

If you need to file a form but the form is missing this key information, Stripe labels the form `Needs attention`.

Refer to the [Get started with tax reporting](https://docs.stripe.com/connect/get-started-tax-reporting.md#understand-tax-form-status) guide to learn more about tax form statuses.

The following information describes how to track what forms have `Needs attention` status, why they have that status, and what to do to get their status to `Ready`.

## Identify forms that need attention

The **Needs attention** tab includes unfiled forms with missing or invalid information and filed forms that require followup, including forms with an `Accepted with errors` filing status.

Check the form’s filing status before choosing a remediation method. Unfiled forms can be updated; forms already accepted by the IRS require a correction.

> Some forms that appear to be below the federal filing threshold can also appear as `Ready` or `Needs attention` due to Grouped TINs or state filing thresholds. [Learn more](https://docs.stripe.com/connect/file-tax-forms.md#below-threshold-forms)

The **Payee details** section lists the missing data that causes the form to have a `Needs attention` status.

Refer to the [Required verification information for taxes](https://docs.stripe.com/connect/required-verification-information-taxes.md) guide for information on what information is needed for each form.

The reasons a form might have a `Needs attention` status include:

- **Missing address:** The *line1*, *city*, *state,* or *postal code* is missing.
- **Missing TIN:** The TIN is missing.
- **Mismatched TIN:** The name and TIN are present on the form, but failed Stripe’s TIN verification with the IRS as they didn’t match IRS records. [Learn more about Tax form TIN status](https://docs.stripe.com/connect/get-started-tax-reporting.md#understand-tax-form-tin-status).
- **Missing name:** The name is missing from the account. This reason is rare.

Use the **Needs attention** filter to retrieve forms based on the reason for the `Needs attention` status.

## Common TIN mismatch causes 

When a name and TIN don’t match IRS records, check for these common causes:

- **Legal name mismatch:** The name uses a nickname, abbreviation, or doing business as (DBA) name instead of the legal name associated with the TIN.
- **TIN type mismatch:** The account uses an employer identification number (EIN) where a Social Security number (SSN) is expected, or the reverse.
- **Incorrect digits:** The TIN contains a typo or transposed digits.

Stripe removes non-digit characters before IRS TIN verification. A missing or extra hyphen alone doesn’t cause an IRS verification mismatch. Use the [remediation options](https://docs.stripe.com/connect/identify-forms-missing-information.md#remediation-options) to correct the name, TIN type, or TIN digits. If the mismatch persists, [contact support](https://support.stripe.com/contact). If you receive a CP2100 or 972CG notice from the IRS, consult your tax advisor about backup withholding requirements.

### TIN formatting and account grouping

Stripe [groups accounts with the same TIN](https://docs.stripe.com/connect/file-tax-forms.md#grouped-tin) to calculate filing thresholds. Grouping can expose differently formatted TIN values, such as TINs with and without hyphens, even when they contain the same digits. An ungrouped account might show **Will not file** while other accounts for the same legal entity show **Ready**.

If accounts with the same TIN aren’t grouped as expected:

1. Identify the affected accounts in the Dashboard and confirm that their TINs represent the same legal entity.
2. Use [remediation options](https://docs.stripe.com/connect/identify-forms-missing-information.md#remediation-options) to update inconsistent TIN values. To normalize TIN formatting, you can use [CSV imports](https://docs.stripe.com/connect/modify-tax-forms.md?method=csv), which remove hyphens, underscores, and spaces from TINs.
3. Allow Stripe to recalculate the forms, then check their grouping and filing statuses again.

You can [override a form’s filing requirement](https://docs.stripe.com/connect/modify-tax-forms.md?method=csv#tax-form-status) if you must file regardless of the calculated threshold status. An override doesn’t correct a mismatched name or TIN.

## Remediation options

There are several ways to fix forms that need attention.

## Scenario A: You’re able to retrieve the data 

These are your options if you already have the missing information or can collect it directly from your connected accounts.

- **Option 1 (Recommended):**  Use the Accounts API to add the missing information to the `Account` objects. After you provide it, it appears in the tax form within 24-36 hours, and the form automatically transitions from `Needs attention` to `Ready`.
- **Option 2:** Use [CSV imports](https://docs.stripe.com/connect/modify-tax-forms.md?method=csv) to add the missing information into the current year’s tax forms. If the CSV process imports all of the required information, the tax form automatically transitions from `Needs attention` to `Ready`. Importing this information using CSV only updates it on the tax form, not in the `Account` objects. As a result, the connected account details view doesn’t show these updates.
- **Option 3**: If you need to update only a few forms, you can directly modify the forms in the Dashboard using the [Tax Form Editor](https://docs.stripe.com/connect/modify-tax-forms.md?method=dashboard).

## Scenario B: You want Stripe to help get the data 

These are your options if you don’t have the required information and you want Stripe to help you obtain it. Stripe recommends combining these options for the best chance of collecting all the information.

### Option 1: Enable e-delivery of tax update alerts 

If you enable e-delivery through an interface built by Stripe, connected account owners eligible for IRS filing receive emails from Stripe requesting confirmation of their tax information and to update their delivery preferences through that interface. If you implemented Connect embedded components, the email directs them to the embedded component. Otherwise, it directs them to the [Stripe Express Dashboard](https://docs.stripe.com/connect/platform-express-dashboard-taxes-walkthrough.md). Connected account owners can then view and edit their personal details, including name, address, and TIN.
![Tax form confirm information email.](https://b.stripecdn.com/docs-statics-srv/assets/tax-form-confirm-information-email-2023.8868bb92bbd3f2fd5fa0e2fe319c11ab.png)

### Option 2: Use Stripe Onboarding to collect missing details 

1. Add the 1099 capability on your accounts [programmatically](https://docs.stripe.com/connect/account-capabilities.md?accounts-namespace=v1#tax-reporting) or [one-by-one](https://docs.stripe.com/connect/dashboard/managing-individual-accounts.md#updating-capabilities) using the Connect Dashboard. By adding the 1099 capability, you make name, address, and TIN a requirement on all your connected accounts. If your connected accounts have more than 600 USD in lifetime volume and don’t have name, address, and verified TIN on file, payouts are paused until Stripe has that information.
   - There’s another feature in private preview called Additional Verifications that allows platforms to add TIN and address requirements on their connected accounts, along with flexibility on when to disable payouts. Contact your account manager to learn more.
2. You can route your user to Stripe to complete their requirements.
   - For accounts with access to the Express Dashboard or embedded components where Stripe owns the requirement collection, Stripe automatically detects when there are `currently_due` requirements (such as address or TIN) on the account and sends the connected account owner an email.
   - For other accounts without access to a Stripe Dashboard, including Custom accounts, follow the process that you use to [update account requirements](https://docs.stripe.com/connect/handling-api-verification.md).
![Verify your personal details.](https://b.stripecdn.com/docs-statics-srv/assets/identity_8.1dc79629776f61a43b06d68a583d6aa4.png)

### Option 3: Request a W-9 from the 1099 form  (Private preview)

If you [collect W-8 and W-9 forms](https://docs.stripe.com/connect/enable-w8-w9-tax-forms.md), you can request a W-9 from the connected account on its 1099 form. The form’s **Payee details** show the status of the connected account’s latest form request under **W-9 form**.

1. Go to [Tax forms](https://dashboard.stripe.com/connect/taxes/forms) and click the form.
2. Click the overflow menu (⋯), then click **Request W-9**.
3. Review the **Enforcement** and **Condition**, which default to your W-8 and W-9 settings, then click **Request W-9**.
4. Copy the remediation link and send it to the connected account. Stripe doesn’t [notify the connected account](https://docs.stripe.com/connect/w8-w9-tax-forms/connected-accounts.md#notify) about the request.

**Request W-9** appears only when the form has a missing or mismatched TIN, for example an `Accepted with errors` filing status. The connected account also can’t have an open or completed W-8 or W-9 form request. It isn’t available if you collect only W-8 forms, for connected accounts with access to the full Stripe Dashboard, or for forms that combine several connected accounts.

For filed forms from tax year 2026 and later with an **Accepted with errors** federal filing status, follow these steps to identify missing or mismatched TINs and request forms in bulk:

1. [Export your 1099 forms as a CSV file](https://docs.stripe.com/connect/modify-tax-forms.md?method=csv#federal-filing-errors).
2. In the `federal_filing_error` column, find rows with `irs_tin_name_mismatch` or `irs_tin_missing`.
3. Create a new CSV file with a `connected_account_id` column. For eligible connected accounts, copy the `stripe_account_id` values from those rows into that column.
4. In the Dashboard, go to [Tax forms > W-8 and W-9](https://dashboard.stripe.com/connect/taxes/w8_w9_forms) and [import the CSV file](https://docs.stripe.com/connect/enable-w8-w9-tax-forms.md#import-a-csv-file) to request forms in bulk.
