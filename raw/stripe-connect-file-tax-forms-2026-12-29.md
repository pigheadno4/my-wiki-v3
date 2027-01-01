<!-- Source URL: https://docs.stripe.com/connect/file-tax-forms -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# File your 1099 tax forms

Learn how to file 1099 forms with the appropriate revenue authorities, such as the IRS and state tax authorities.

Before you can file your 1099 tax forms, you must make sure they’re complete and accurate.

> #### Getting your 1099 Forms
> 
> If you work for or use a platform that pays you through Stripe and want to learn about your 1099 forms and how to retrieve them, see [1099 tax forms](https://support.stripe.com/express/topics/1099-tax-forms).

## Obtain “Ready” status

Stripe categorizes your tax forms as follows:

- [Won’t file](https://docs.stripe.com/connect/get-started-tax-reporting.md#understand-tax-form-status)
- [Needs attention](https://docs.stripe.com/connect/get-started-tax-reporting.md#understand-tax-form-status)
- [Ready](https://docs.stripe.com/connect/get-started-tax-reporting.md#understand-tax-form-status)

Stripe automatically identifies forms if they exceed the IRS or state filing thresholds as `Ready` **or** `Needs attention`:

You must obtain a `Ready` status before you can file your tax forms.

Forms in `Needs attention` status might be missing the name, taxpayer identification number (TIN), or part of the address. You can provide missing information by updating the connected account from the [Connected accounts](https://dashboard.stripe.com/connect/accounts) page in your Dashboard or by [updating the tax form](https://docs.stripe.com/connect/modify-tax-forms.md).

Forms with federal filing status or state filing status of `Will not file` are below either the IRS or State thresholds. When a form doesn’t meet the threshold set at the federal or state level it’s not filed with that respective tax authority. You can file tax forms that are below the threshold or are incomplete by specifying [filing requirements](https://docs.stripe.com/connect/modify-tax-forms.md?method=csv#tax-form-status) in a CSV import. You can also use filing requirements to omit a tax form from filing.

## Ready or Needs Attention forms that appear below threshold 

Some forms with totals that might seem below the [federal threshold](https://docs.stripe.com/connect/tax-reporting.md#1099-nec) can also show up as `Ready` or `Needs Attention` for two reasons:

- Grouped TIN
- The state threshold is lower than the IRS threshold

### Grouped TIN

Per IRS regulations, when multiple forms share the same Tax Identification Number (TIN), Stripe calculates each form’s filing eligibility based on the aggregate total of all those forms. As a result, an individual form that appears to be below the IRS threshold can still require filing because the total amount of all forms sharing its TIN exceeds the threshold.

When Stripe calculates the aggregate total of forms that share the same TIN, it includes a maximum of 100 forms. If you have more than 100 forms that share the same TIN, manually verify their filing eligibility.

Stripe files each form separately, regardless of whether it shares a TIN with other forms.

If an account is grouped, a **Grouped** label appears in the Dashboard.

To determine which forms share the same TIN, enter the ID of the form in the **Forms grouped with** filter and apply the filter.

### The state threshold is lower than the IRS threshold

Another reason why a form might appear as `Ready` or `Needs attention` for the IRS is that the form needs to be filed to a state that is part of the Combined Federal and State Filing (CFSF) program. For CFSF states, forms filed to the IRS are automatically forwarded to the appropriate state, eliminating the need to file separately to the state. Check the [1099 form requirements by state](https://docs.stripe.com/connect/tax-forms-state-requirements.md#check-1099-form-requirements-by-state) section to determine which states are part of the CFSF program and have lower state filing thresholds than the IRS.

## Confirm tax form settings

Confirm the accuracy of your payer information and [tax form settings](https://docs.stripe.com/connect/tax-form-settings.md) before filing. You’ll reconfirm some tax form settings in the filing process, but you should also confirm the tax form settings before filing.

## File your tax forms

When you’re ready to file, perform one final check of the forms that are in a `Ready` state. Clicking **File** automatically pulls forms in a `Ready` state (or `Ready!` if you applied filing requirements) into the filing process.

If needed, you can complete the filing process more than once and file forms in batches as they become `Ready`. The forms for the IRS and the States will be filed at the same time. There’s no option to file forms with the IRS and States separately.

> If you have forms in a `Needs Attention` state and want to file them as they are, you can override the form status by [explicitly updating the filing requirement](https://docs.stripe.com/connect/modify-tax-forms.md?method=csv#tax-form-status).

1. From the [Tax reporting](https://dashboard.stripe.com/connect/taxes/forms) view in the Dashboard, click **File** to begin the filing process.

2. Confirm your payer information. To change any payer information, close the filing process and go to your tax form settings. If you file forms with incorrect payer information, the IRS requires you to mail a letter with the corrections.

3. Confirm the settings for specific tax form types. To change the settings, close the filing process and go to your tax form settings.

4. Accept a standard IRS penalty of perjury statement.

   If you aren’t filing any 1099 tax form corrections, you can disregard delivery preferences for form corrections. Choose either **Mail** or **None** and proceed with filing your forms. Stripe delivers tax forms according to your [delivery settings](https://dashboard.stripe.com/settings/connect/tax_forms).

5. Click **File tax forms** to queue your tax forms for automatic filing with the IRS.

After you click **File tax forms**, a **Success** message appears.

## After filing your 1099 tax forms

After you submit your filing request, Stripe collects and transmits your forms to the IRS and applicable state reporting agencies, and delivers forms to your connected accounts based on your delivery settings.

If you’ve enabled e-delivery, Stripe immediately emails your connected accounts so they can access forms in the Stripe Express Dashboard. For postal delivery, USPS first class mail can take up to 10 business days.

If you need to file a form with both the IRS and the state, the form is sent only one time to the connected account user. For more information, see [Deliver tax forms](https://docs.stripe.com/connect/deliver-tax-forms.md).

## Understand tax form status

To help you determine if you need to take action on any forms, the status of filed tax forms updates automatically.

### Federal filing status

The IRS typically responds within 5 business days. After the IRS processes your filing, the Federal filing status changes from `Filed` to `Accepted`, `Accepted with errors`, or `Rejected`. Learn more about common [rejection reasons](https://docs.stripe.com/connect/correct-tax-forms.md#rejection-reasons). In a sandbox, the status usually updates within a few minutes. See [Test 1099 integrations](https://docs.stripe.com/connect/test-tax-reporting.md#file-tax-forms-in-a-sandbox).

For tax year 2026 and later, Stripe displays `Accepted with errors` when the IRS accepts a form but reports an issue that requires followup. The form isn’t rejected, but you need to resolve the reported issue.

Review the warning on the form and take the recommended action:

- **Name and TIN don’t match IRS records**: Verify the payee’s legal name and taxpayer identification number (TIN), then file a correction.
- **Missing TIN**: Add the payee’s TIN and file a correction.
- **Other errors**: [Contact Stripe support](https://support.stripe.com/) for help.

An `Accepted with errors` form is an accepted filing, not a rejected filing. To resolve the reported issue, follow the instructions to [correct a tax form](https://docs.stripe.com/connect/correct-tax-forms.md). For tax years before 2026, accepted forms continue to display `Accepted`, including when the IRS reported an error.

### State filing status

States have varied timelines for submission results. In most cases, state filings can take up to 14 days for the **State filing status** to move from `Filed` to either `Accepted` or `Rejected`. Learn more about common [rejection reasons](https://docs.stripe.com/connect/correct-tax-forms.md#rejection-reasons).

> The `Rejected` status implies that the form was either rejected by the State after submission, or that the State refused to accept the information during submission.

For applicable forms filed through the Combined Federal/State Filing (CF/SF) program, the State filing status can also display `Accepted with errors`. This status mirrors the IRS response; it doesn’t represent a separate error response from the state. Review the warning on the form for the recommended action.

### Delivery status

For electronic delivery, the delivery status changes to `Delivered` a few minutes after the email is delivered.

For postal mail, the delivery status changes to `Delivered` after Stripe’s postal delivery partner confirms that the mailing is delivered. That can take several days.

A delivery status of `Failed` means that an issue prevented the mailing from being completed. This typically occurs when the mailing address on file contains errors.
