<!-- Source URL: https://docs.stripe.com/connect/w8-w9-tax-forms/manage -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Manage W-8 and W-9 form requests

Monitor the status of forms you requested from your connected accounts.

After you [enable](https://docs.stripe.com/connect/enable-w8-w9-tax-forms.md) and configure W-8 and W-9 form collection from your connected accounts, you can review their status in the [Tax forms](https://dashboard.stripe.com/connect/taxes/w8_w9_forms) page. You can also withdraw form requests and download submitted forms they submit.

## Form statuses 

You can review the most recent form request status of all your connected accounts, or use the tabs to filter by a specific status.

| Tab | Description |
| --- | --- |
| **Needs attention** | Stripe reviewed the submitted form and asked the connected account to submit it again. The form’s details list the **Validation issues**. |
| **Requested** | Stripe requested a form from the connected account, and the connected account hasn’t submitted it yet. |
| **Submitted** | A US connected account submitted a W-9, and Stripe is waiting for the TIN matching result, or the name and TIN don’t match IRS records. A mismatch shows **Name and tax ID need review** under **Needs attention** in the form’s details, but the form stays on this tab. See [How Stripe verifies the form](https://docs.stripe.com/connect/w8-w9-tax-forms/connected-accounts.md#verification). |
| **Accepted** | Stripe accepted the form. Stripe accepts W-8 forms, and W-9 forms from connected accounts outside the US, when the connected account submits them. Stripe accepts a W-9 from a US connected account when TIN matching confirms its name and TIN. |
| **Not requested** | You haven’t requested a form from the connected account, or you withdrew the request. |

Statuses and tab counts can take a few minutes to update after a change. The page shows 20 connected accounts at a time.

## Find connected accounts 

Click **Filter** to narrow the list. You can filter by country, connected account ID, name, email address, form type, the date the form was last updated, and the date the connected account was created.

The **Form type** column shows which form the connected account submitted: **W-9**, **W-8 Substitute**, **W-8BEN**, or **W-8BEN-E**.

## View a connected account’s form 

Click a connected account to open its details. The details show:

- The form status, form type, and when the form was last updated.
- When you requested the form and when the connected account submitted it.
- The country and signature date on the form and, for a W-9, the tax classification.
- Any **Validation issues**: **Name and tax ID need review**, **Address or tax residency needs review**, **Tax classification needs review**, **Supporting documentation needs review**, **Account and form information need review**, or **Form information needs review**.

## Withdraw forms 

1. Select individual connected accounts from the **All**, **Requested**, or **Needs attention** tabs. You can also select the checkbox in the table header to select all the connected accounts of that status shown on the current page.
2. Click **Manage requests**.
3. Click **Withdraw forms**.
4. Repeat for connected accounts on another page or a different status tab, if necessary.

Stripe immediately closes the open request, and the connected account moves to **Not requested**. Submitted and accepted forms aren’t affected.

To withdraw requests from all connected accounts on the current tab that match your filters, leave all connected accounts unselected.

1. Click **Manage requests**.
2. Click **Withdraw forms**.
3. Click **Withdraw forms** again to confirm.

You can withdraw requests from up to 10,000 connected accounts at a time. The job appears on the [Exports and imports](https://docs.stripe.com/connect/w8-w9-tax-forms/manage.md#jobs) tab.

To withdraw requests from multiple connected accounts at one time, click **Import**, choose **Withdraw**, and upload a CSV file with a `connected_account_id` column. Leave any enforcement columns blank. To start from a template, click **Download template**, then **Template for withdrawing requests**. For the file format, see [Import a CSV file](https://docs.stripe.com/connect/enable-w8-w9-tax-forms.md#import-a-csv-file).

To withdraw a single connected account’s request, go to its page in the Dashboard. Under **Actions required**, click the **W8/W9 tax form** requirement, then click **Remove requirement**.

## Download a submitted form 

[Eligible team members](https://docs.stripe.com/connect/w8-w9-tax-forms.md#roles) can download a form that’s on the **Needs attention**, **Submitted**, or **Accepted** tab as a PDF:

1. Click the connected account.
2. Click **Download form**.

You must turn on two-step authentication in your [user settings](https://dashboard.stripe.com/settings/user) to download forms. In live mode, Stripe asks you to verify your identity before the download starts.

> #### Protect downloaded forms and exports
> 
> PDFs include the connected account’s full TIN. Exported CSV files include personal details such as names, addresses, and, for Form W-8BEN, dates of birth. Store and share these files securely.

## Export form data 

Export your connected accounts’ current forms as CSV or PDF files that you can download. Exports include only forms with the **Needs attention**, **Submitted**, or **Accepted** status. If none of the connected accounts you select has one, you can’t click **Export**.

1. Choose the forms to export:
   - To export all forms on the current tab, apply any filters and don’t select any connected accounts.
   - To export specific forms, select their connected accounts, or select the checkbox in the table header to select all the connected accounts on the current page.
2. Click **Export**.
3. Choose **Export CSV** or **Export PDF**.
4. For a CSV export, toggle **Include TINs** to either include the last 4 digits of each TIN or mask the TIN columns.
5. Click **Export**.

Stripe opens the **Exports and imports** tab, where you can view progress and click finished jobs to see their results and download their files.

- **CSV export**: A ZIP file with one CSV file for each form type up to 100,000 rows. Form types with more than 100,000 rows have multiple files. Each row contains one connected account’s current form, including its status, signature date, and the details that the form collects.
- **PDF export**: A ZIP file with one PDF for each connected account’s form, up to 30,000 connected accounts. Exports with more than 30,000 connected accounts have multiple ZIP files. Each PDF’s name contains the connected account ID and the form type.

If Stripe skips or fails any connected accounts, the export also includes a report that lists them. The report has the `account_id`, `form_type`, `outcome`, and `reason` columns, where `outcome` is `skipped` or `failed`. For a PDF export, click **Download files** to show the download links. Export files expire 7 days after Stripe creates them. Stripe doesn’t email you when an export finishes.

Exports have the following requirements and limits:

- You must turn on two-step authentication in your [user settings](https://dashboard.stripe.com/settings/user) to export forms and download export files. In live mode, Stripe might ask you to verify your identity.
- You can run one CSV export and one PDF export at a time in each mode.
- A PDF export can include up to 1 million forms.
- A job that requests or withdraws forms doesn’t block an export, but the export might not include the job’s changes until it finishes.

## Track form jobs 

The **Exports and imports** tab lists the request, withdrawal, and export jobs in the current mode, whether initiated by a newly created, individually selected, or bulk uploaded connected accounts. Jobs started from your filters show **Current filters**. Each row shows the action, where the job started, its status, and when its files expire. Click a job to see how many connected accounts it changed, skipped, or failed, and to download its report.

| Status | Description |
| --- | --- |
| **Validating** | Stripe is checking the uploaded CSV file. Exports skip this status. |
| **In progress** | Stripe is updating the connected accounts or preparing the export files. |
| **Completed** | Stripe processed every connected account in the job. |
| **Partially succeeded** | Stripe processed the job, but some connected accounts failed. The report lists them. |
| **Failed** | Stripe couldn’t process the job, or stopped it before it finished. The job’s details show the reason. For a request or withdrawal job, connected accounts that Stripe changed before it stopped stay changed. |

Click **Download CSV** to download a job’s report. For the columns of request and withdrawal reports, see [Validation report](https://docs.stripe.com/connect/enable-w8-w9-tax-forms.md#validation-report) and [Result report](https://docs.stripe.com/connect/enable-w8-w9-tax-forms.md#result-report). For export reports, see [Export form data](https://docs.stripe.com/connect/w8-w9-tax-forms/manage.md#export). Reports and uploaded files for request and withdrawal jobs expire 400 days after the job starts.

The tab refreshes while a job runs. Stripe doesn’t email you when a job finishes. If a request or withdrawal job doesn’t finish within two hours, or an export stops making progress for two hours, the job fails with **The job timed out.**

## See also

- [File 1099 tax forms](https://docs.stripe.com/connect/file-tax-forms.md)
