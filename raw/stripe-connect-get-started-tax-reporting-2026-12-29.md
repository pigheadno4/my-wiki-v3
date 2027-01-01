<!-- Source URL: https://docs.stripe.com/connect/get-started-tax-reporting -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Get started with tax reporting

Use the Stripe 1099 tax reporting product to create, modify, file, and deliver tax forms for your connected accounts.

Stripe provides [capabilities](https://docs.stripe.com/connect/account-capabilities.md?accounts-namespace=v1#tax-reporting) and a tax reporting dashboard to help platforms meet their [tax reporting obligations](https://support.stripe.com/questions/1099-tax-reporting-and-filing-for-platforms-and-marketplaces).

Log in to your Stripe account and use the [Tax reporting](https://dashboard.stripe.com/connect/taxes/forms) view in the Dashboard to create, modify, file, and deliver 1099 tax forms for your connected accounts. If you use a [team](https://docs.stripe.com/get-started/account/teams.md), only team members with the Tax Analyst or Administrator [user role](https://docs.stripe.com/get-started/account/teams/roles.md) can access all tax-related features.

## Before you begin

To file 1099 forms through Stripe, your platform must provide a valid US taxpayer identification number (TIN) for the payer. The IRS [requires issuers to have an EIN or SSN](https://www.irs.gov/pub/irs-efile/iris-working-group-qa-04092025.pdf#page=3) to file through the Information Returns Intake System (IRIS).

## Tax season 2026 checklist 

Follow this guide to help you prepare for tax season.

> #### Key dates
> 
> - **November 3**: If you’re using e-delivery, Stripe begins outreach to your connected accounts.
> - **January 4**:  Last recommended day to enable Stripe [outreach](https://docs.stripe.com/connect/platform-express-dashboard-taxes.md) to your connected accounts to automatically collect paperless delivery consent and tax information.
> - **January 12**: (Tentative) The first date you can e-file tax forms in your Stripe Dashboard.
> - **January 15**: Last day that Stripe *could* send pre-filing outreach to your connected accounts
> - **January 22**: Latest recommended date to e-file tax forms in your Stripe Dashboard to have forms postmarked by the IRS deadline.
> - **February 1**: The IRS deadline to postmark 1099 tax forms to your connected accounts.
> - **February 12**: The last day that identity updates will automatically sync onto 1099 tax form drafts for tax year 2026.

Action forms in the `Needs attention` state to get missing name, address, and taxpayer ID (SSN or EIN) details from your connected accounts—you need this information for filing.

## Get ready for tax season

- [Configure](https://docs.stripe.com/connect/get-started-tax-reporting.md#set-tax-form-default-settings) your platform’s tax settings for tax year 2026. You need to do this even if you previously used the Stripe 1099 tax reporting product.
- Start reviewing [forms in the Needs attention state](https://docs.stripe.com/connect/identify-forms-missing-information.md) with missing tax information.
- Starting in September, you can edit tax forms [in your Dashboard](https://docs.stripe.com/connect/modify-tax-forms.md?method=dashboard) or through [CSV](https://docs.stripe.com/connect/modify-tax-forms.md?method=csv).
  - Provide any [missing identity information](https://docs.stripe.com/connect/identify-forms-missing-information.md) required for filing.
  - (Optional) [Update form totals](https://docs.stripe.com/connect/modify-tax-forms.md) to reflect payment transactions outside of Stripe.
  - (Optional) [Export transaction logs](https://docs.stripe.com/connect/calculation-methods.md#export-transaction-logs) to check which Stripe transactions have contributed to a 1099 form’s total.
- If you’re planning to use e-delivery, enable both e-delivery and outreach from Stripe as delivery preferences in your [tax form settings](https://dashboard.stripe.com/settings/connect/tax_forms).

## Prepare for Stripe outreach to your connected accounts [October 30th]

- Publish a support article explaining the tax timeline and your partnership with Stripe for taxes. View the [example article](https://docs.stripe.com/connect/platform-express-dashboard-taxes-faqs.md).
- Required for e-delivery:
  - Identify missing email addresses using the *Missing Email Address* filter in your 1099 dashboard or by [exporting tax forms](https://docs.stripe.com/connect/modify-tax-forms.md?method=csv) as a CSV and looking for blank entries in Column B. Add missing email addresses using the Accounts API.
  - Make sure that your [Connect branding settings](https://dashboard.stripe.com/settings/connect/stripe-dashboard/branding) and your [support email address](https://dashboard.stripe.com/settings/public) are up to date.
  - Prepare your support teams for tax season 2026. View the [example FAQs](https://docs.stripe.com/connect/platform-express-dashboard-taxes-faqs.md) your support team might receive from your connected accounts.
- Recommended for e-delivery:
  - Notify your connected accounts when Stripe outreach occurs. View the [example email copy](https://docs.stripe.com/connect/platform-express-dashboard-taxes-communication.md#email-template-post-stripe-email).

## Review tax form totals and identity information [December 31]

- Stripe begins [outreach](https://docs.stripe.com/connect/platform-express-dashboard-taxes-walkthrough.md) to your connected accounts starting the week of November 3 if you opted in to e-delivery or outreach from Stripe. We recommend opting in by **January 4** so we can contact all of your accounts for pre-filing confirmation by January 15, the last possible day for automated outreach from Stripe. We don’t send outreach emails to platforms’ connected accounts until *7 days* after you enable the setting.
- Continue [actioning forms](https://docs.stripe.com/connect/identify-forms-missing-information.md) in `Needs attention` and reach out to accounts with missing information.
- Audit tax calculations on some 1099 tax forms.
- Verify your [tax form settings](https://dashboard.stripe.com/settings/connect/tax_forms) so you’re ready to file 1099 tax forms in January.

## Prepare, file, and deliver 1099 tax forms [January 22]

- Input [State Tax Registration](https://docs.stripe.com/connect/tax-forms-state-requirements.md) or withholding numbers for all states where you plan to file.
- [File tax forms](https://docs.stripe.com/connect/file-tax-forms.md) in your Stripe Dashboard no later than January 22. You can begin filing forms on January 12.
  - When you press ‘File’ Stripe files any forms in a ‘Ready’ or ‘Ready!’ state.
    - If you have forms in a ‘Needs Attention’ state and wish to file them, you need to [explicitly update the filing requirement](https://docs.stripe.com/connect/modify-tax-forms.md?method=csv#tax-form-status) for these forms before filing.
- Stripe e-delivers or postmarks tax forms for postal delivery by February 1.
- After February 12, payee identity updates (name, TIN, address) stop flowing onto the 1099 tax forms that haven’t been filed yet. This doesn’t impact forms that you already filed by February 12.

## Set tax form default settings

To configure tax form settings, log in as the account owner. If you use a team, any user with the Administrator role for your account can configure these settings.

We recommend that you use a tax advisor to determine which options are right for your business. You can change almost all [tax form settings](https://docs.stripe.com/connect/tax-form-settings.md) at any time for the forms that you haven’t filed.

1. In the Dashboard, open [Tax reporting](https://dashboard.stripe.com/connect/taxes/forms), and then click **Get started**.

2. Choose the default settings for your connected accounts:

   - The tax form to generate.
   - The [calculation method](https://docs.stripe.com/connect/calculation-methods.md) to use for your tax form totals.
   - The type of filer for your business.
   - The kind of transactions you process.

3. Confirm the business information that displays as the **Payer details** on all of your tax forms. Make any necessary changes.

4. Add state registration or withholding IDs for the states you plan to file with. You can enter these at any time in the future through [tax form settings](https://docs.stripe.com/connect/tax-form-settings.md). If you intend to file in either Delaware or Pennsylvania, include your state IDs during this step to prevent possible rejection of your filings.

5. Choose your delivery preferences to meet IRS obligations around delivering 1099 forms to payees. We offer two forms of [delivery](https://docs.stripe.com/connect/deliver-tax-forms.md):

   - **E-delivery through an interface built by Stripe**: Owners of eligible connected accounts receive an electronic copy of the 1099 form through their Stripe interface. If the connected account previously didn’t have access to a Stripe interface, they can use the Stripe Express Dashboard or Stripe Embedded Components. Stripe sends an email invite to the connected account owners to confirm their tax details, collect their consent, and provide access to the electronic copy of the form. If optional postal delivery is enabled, connected accounts can also request paper copies. Learn more about [how e-delivery works](https://docs.stripe.com/connect/express-dashboard-taxes.md).

   - **Paper delivery through postal mail**: Stripe delivers the 1099 forms to the owners of eligible connected accounts through postal mail based on the address on the tax form. Confirm your US return mailing address for postal delivery. If e-delivery is enabled, but the connected account hasn’t provided e-delivery consent at the time of filing, we fall back on postal delivery to meet IRS obligations. See [Connect pricing](https://stripe.com/connect/pricing) for postal delivery fees.

6. Review and confirm your tax form settings. After you confirm, the **Tax reporting** page opens, where you can view your tax forms for 2026.

## View and filter tax forms

View and filter your connected accounts’ tax forms on the **Tax reporting** page in the Dashboard.

1. In the Dashboard, open [Tax reporting](https://dashboard.stripe.com/connect/taxes/forms).

2. Select the appropriate tab to filter the forms displayed.

   To display **State filing status**, **Federal filing status**, or **Delivery filing status** instead of **Overall filing status**, click the gear icon to the right of the column heading and select the status to display.

3. Apply filters to narrow the results. For example, select **Payee name** and enter all or part of a name. Only forms for payees whose names match your entry appear in the results.

You can use the following filters to display tax forms:

| Filter name | Filter values |
| --- | --- |
| Type | Type of tax form: 1099-K, 1099-MISC, or 1099-NEC |
| Overall filing status | Overall status of tax form: Won’t file, Needs attention, Ready, Filing, Accepted, Accepted with errors, or Rejected |
| Federal filing status | Status of the Federal tax form: Won’t file, Needs attention, Ready, Filing, Accepted, Accepted with errors, or Rejected |
| State filing status | Status of the State tax form: Won’t file, Needs attention, Ready, Filing, Accepted, Accepted with errors, or Rejected |
| Delivery status | Delivery status of the tax form: Won’t deliver, Needs attention, Ready, Scheduled, Delivering, Delivered, Failed |
| Postal delivery status | Postal delivery status of the tax form: Won’t deliver, Needs attention, Ready, Scheduled, Delivering, Delivered, Failed |
| Electronic delivery status | Electronic delivery status of the tax form: Won’t deliver, Needs attention, Ready, Scheduled, Delivering, Delivered, Failed |
| Pre-filing confirmation status | Status of Stripe’s pre-filing outreach: Not eligible, Queued, Sent |
| Stripe merchant ID | Tax forms for the specified merchant ID |
| Forms grouped with | Tax forms grouped with the specified tax form ID |
| Payee name | Tax forms for the payee |
| Payee state | Tax forms for the payee’s state |
| Needs attention | Needs attention status: Any reason, Address, Business name, TIN - Any reason, TIN - Missing, TIN - Mismatch |
| YTD volume | Tax forms with the specified year-to-date volume |
| Correction | Correction status: Correction, Original |
| Threshold | State or federal threshold status: Meets federal threshold, Meets state threshold, Meets any threshold, Meets state and federal threshold, Meets neither state nor federal thresholds |
| Email address | Tax forms with the specified email address |
| Missing email address | Filter for tax forms that either have or don’t have email addresses: True, False |
| Delta values | Filter for tax forms with delta values: With delta values, Without delta values |
| Standalone forms | Filter for standalone tax forms: All standalone forms, No standalone forms |
| Paperless delivery consent | Status of paperless delivery (e-delivery) consent collection: Provided, Not provided, Revoked |
| Grouped TIN | Tax forms that have grouped TINs: Grouped forms only, No grouped forms |

## Understand tax form status

Stripe automatically calculates the overall status for each tax form, and allows you to apply filing requirements for each form as appropriate. The [filing requirement](https://docs.stripe.com/connect/modify-tax-forms.md?method=csv#tax-form-status) appears as a visual indicator in the tax form status. You can view the status for both State and Federal tax forms.

| Status | Description | Next steps |
| --- | --- | --- |
| Accepted | The IRS or state accepted the tax form. | No further action required. |
| Accepted with errors | For tax year 2026 and later, the IRS accepted the tax form but reported an issue that requires followup. | Review the filing status warning and follow the instructions to [correct a form accepted with errors](https://docs.stripe.com/connect/correct-tax-forms.md#correct-a-form-accepted-with-errors). |
| Filing | The tax form has been queued for transmission to the IRS or state, and will be sent shortly. | No further action required. |
| Filed | The tax form was sent to the IRS or state, but hasn’t been accepted yet. | No further action required. |
| Exported | The tax form was included in a state filing export, which you can find on the [bulk jobs listing](https://dashboard.stripe.com/connect/taxes/forms/?showJobs=true). | You must download the export and manually submit these to the appropriate state reporting agency. |
| Needs attention | The tax form is above the IRS or state threshold, but requires additional information before filing. | Most tax forms require additional information before filing. You can [update the form](https://docs.stripe.com/connect/modify-tax-forms.md) or update the connected account. If you determine that you shouldn’t file the tax form, or you want to file with incomplete information, you can [update the filing requirement](https://docs.stripe.com/connect/modify-tax-forms.md). |
| Ready | The tax form is above the IRS or state threshold and ready to file. | File most tax forms. If you determine that you shouldn’t file the tax form, you can [update the filing requirement](https://docs.stripe.com/connect/modify-tax-forms.md). |
| Rejected | The IRS or state rejected the tax form. | Review the IRS [information return penalties](https://www.irs.gov/government-entities/federal-state-local-governments/increase-in-information-return-penalties), and your connected accounts’ tax forms for incorrect names or tax identification numbers. You have 60 days from the initial submission to file corrected tax forms to the IRS. Learn more about [handling rejections](https://docs.stripe.com/connect/correct-tax-forms.md#correction-reasons). |
| Won’t file | The tax form is below the IRS or state threshold, or was overridden and won’t be filed. | Most tax forms don’t require further action. If you determine that you should file the tax form, (for example, if the connected account has withholding data), you can [update the form](https://docs.stripe.com/connect/modify-tax-forms.md). |

## Understand tax form TIN status

Platforms need valid TINs on the tax forms to make sure that the IRS or state accepts the forms, and Stripe displays the status of the TIN in the Tax Form Editor as follows:

| Status | Description | Next steps |
| --- | --- | --- |
| Verified | Name & TIN are verified | No further action required. |
| Mismatch | Name + TIN didn’t match the records in IRS and need to be resolved before filing | Follow up with the account to get a name + TIN that matches IRS records. If you still want to file the form in this state, change the [Filing requirement](https://docs.stripe.com/connect/modify-tax-forms.md?method=csv#tax-form-status) to **Required even if incomplete**. |
| Overwritten | The platform has overwritten the Name or TIN | Verify the name + TIN directly with the IRS or use a third party TIN verification tool. You can still file this form in this status. |
| Provided | Name and TIN were inherited from Connect Settings, but Stripe didn’t verify. | Verify the name + TIN directly with the IRS or use a third party TIN verification tool. You can still file this form in this status. |
| Missing | Name or TIN not provided and needs to be resolved before filing | Follow up with the account to get a name + TIN that matches IRS records. If you still want to file the form in this state, change the Filing requirement to **Required even if incomplete**. |

## Understand tax form delivery status

Stripe sends your tax forms using the delivery method you set for your account, either mail or e-delivery. The [Tax reporting](https://dashboard.stripe.com/connect/taxes/forms) page shows the delivery status for your tax forms. The following table describes each possible delivery status.

| Status | Description | Next steps |
| --- | --- | --- |
| Delivered | The forms were successfully delivered. | No further action required. |
| Delivering | The forms were sent, but haven’t been received. | No further action required. |
| Failed | The forms weren’t successfully delivered. | No further action required. |
| Needs attention | The forms are ready to send, but require additional information. | Most tax forms require additional information before delivering. You can update the form or update the user information for the connected account. |
| Ready | These forms are sent when the forms are filed. | No further action required. |
| Scheduled | The forms are scheduled for delivery. | No further action required. |
| Won’t deliver | The forms won’t be delivered. | No further action required. |

## Update tax forms 

You can [Update 1099 tax forms](https://docs.stripe.com/connect/modify-tax-forms.md) for the current year and choose whether or not to include tax identification numbers (TIN).
