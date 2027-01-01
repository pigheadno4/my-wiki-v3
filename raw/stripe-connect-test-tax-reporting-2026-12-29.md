<!-- Source URL: https://docs.stripe.com/connect/test-tax-reporting -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Test 1099 integrations

Test Stripe 1099 tax reporting integrations.

You can test most of the Stripe 1099 tax reporting integration in a sandbox at any time of year, including filing forms and receiving filing status updates. Use this guide to learn what you can and can’t test, and how to work around the limitations.

Use [Sandboxes](https://docs.stripe.com/sandboxes.md) to test your integration. To create and retrieve sandbox corrections, see [Test the Tax Form Corrections API in a sandbox](https://docs.stripe.com/connect/test-tax-form-corrections.md).

## What you can test in a sandbox 

You can use a sandbox to test your embedded components, API integration, and the filing lifecycle. Specifically:

- You can verify that your embedded component renders correctly in your product’s UI.
- You can confirm that your API integration is structured correctly (authentication, API calls, and error handling).
- You can [file 1099 forms](https://docs.stripe.com/connect/test-tax-reporting.md#file-tax-forms-in-a-sandbox) and see their federal and state filing status update within minutes.
- You can receive [tax.form.updated webhooks](https://docs.stripe.com/connect/test-tax-reporting.md#using-the-tax-form-updated-webhook) for filed forms and confirm that your endpoint handles filing status changes.

If you can’t access the tax reporting Dashboard in your sandbox, contact your Stripe account team to enable access.

## File tax forms in a sandbox 

You can file 1099 forms in a sandbox at any time of year. You don’t need to wait for the IRS filing season to open. Use the same steps as in live mode to [file your tax forms](https://docs.stripe.com/connect/file-tax-forms.md#file-your-tax-forms) from the [Tax reporting](https://dashboard.stripe.com/test/connect/taxes/forms) view in the Dashboard.

After you file, Stripe processes your sandbox forms immediately instead of on the live filing schedule:

- **Federal filing**: Stripe submits the forms to the IRS test environment. The **Federal filing status** changes from `Filed` to `Accepted`, `Accepted with errors`, or `Rejected`, usually within a few minutes. The IRS test environment runs most of the same validations as live IRS filing, but forms you file in a sandbox don’t count as filed with the IRS.
- **State filing**: For forms that Stripe files directly with a state, Stripe simulates state filing. Forms aren’t sent to state tax authorities, and the **State filing status** changes to `Accepted`. For forms filed through the [Combined Federal/State Filing (CF/SF) program](https://docs.stripe.com/connect/tax-forms-state-requirements.md#check-1099-form-requirements-by-state), the **State filing status** matches the **Federal filing status**.

Stripe immediately files only original forms for tax year 2025 and later. Corrections and replacements aren’t filed immediately.

### Filing timeouts 

Stripe waits about 3.5 minutes for the IRS test environment to return a result. If the IRS test environment doesn’t respond in that time, Stripe changes the **Federal filing status** of every form in that filing to `Rejected`. These forms don’t show a rejection reason. A rejection caused by a timeout doesn’t indicate a problem with your form data.

### Simulate an IRS TIN mismatch 

To test how your integration handles a form that the IRS accepts with a taxpayer identification number (TIN) mismatch, set the form’s payee name to `irs_iris_tin_mismatch` before you file. For example, set the `payee_name_line_1` field in a [CSV import](https://docs.stripe.com/connect/modify-tax-forms.md?method=csv#1099-csv-schema). The payee name must match this value exactly.

Stripe still submits the filing to the IRS test environment. After the IRS test environment receives the filing, Stripe adds the TIN mismatch error to forms with the matching payee name. For tax year 2026 and later, those forms display `Accepted with errors`. Forms for tax year 2025 display `Accepted`.

If the submission doesn’t reach the IRS test environment, Stripe doesn’t simulate the mismatch, and the filing follows the normal status and [timeout](https://docs.stripe.com/connect/test-tax-reporting.md#filing-timeouts) behavior.

## Validate your live filing 

An `Accepted` status in a sandbox comes from the IRS test environment and doesn’t guarantee that the IRS accepts your live forms. Validate your live filing after the IRS filing season opens in January.

## Use the tax.form.updated webhook 

Stripe sends the `tax.form.updated` webhook when a form is filed or when its IRS or state filing status changes (for example, from `filed` to `accepted` or `rejected`). Stripe sends these webhooks for forms filed in a sandbox, so you can [file forms in a sandbox](https://docs.stripe.com/connect/test-tax-reporting.md#file-tax-forms-in-a-sandbox) to test your webhook handler against real status changes. The event includes the form ID, updated status, and relevant filing metadata. Use this to confirm that your application handles status changes correctly.

To receive `tax.form.updated` webhooks, create a webhook endpoint with the [Tax Forms API beta](https://docs.stripe.com/connect/deliver-tax-forms.md#notifications) `Stripe-Version` header.

Verify incoming [webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before processing events from Stripe. If your endpoint uses network allowlisting, use the [Stripe public IP addresses](https://docs.stripe.com/ips.md).

## E-delivery and the documents embedded component

In live mode, when a form is filed, Stripe sends an email notification to connected accounts that have given e-delivery consent (if the Stripe outreach program is enabled, or if the platform has submitted consent through the API). The email contains a link to the form, which the connected account can view through the documents embedded component.If the documents embedded component returns empty for a connected account, check:

- Whether the account has any filed and e-delivered forms on record.
- Whether the account’s e-delivery consent has been recorded correctly.
- Whether the component is configured to display the correct form types.

## Timing expectations

The IRS e-filing portal typically opens in mid-January. The Stripe filing season for live mode begins at that time. Filing in a sandbox isn’t tied to the filing season.

IRS filing deadlines depend on the form type:

- Form 1099-NEC: January 31 for both paper and electronic filing.
- Forms 1099-MISC and 1099-K: February 28 for paper filing and March 31 for electronic filing.

Recipient copies are generally due by January 31, whether delivered by mail or electronically. For Form 1099-MISC reporting amounts in boxes 8 or 10, the recipient deadline is February 15.

These deadlines fall in the year following the tax year. If a deadline falls on a Saturday, Sunday, or legal holiday, it moves to the next business day. See the [IRS general instructions](https://www.irs.gov/instructions/i1099gi) for filing and recipient delivery requirements.

Plan your integration testing timeline to test component rendering, API calls, sandbox filing, and webhook handling before filing season, with live validation occurring in January after the portal opens.
