<!-- Source URL: https://docs.stripe.com/revenue-recognition/chart-of-accounts/bulk-account-mappings -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Bulk account mapping

Simultaneously upload multiple chart of accounts mappings to simplify your Stripe to general ledger setup.

The Bulk Account Mapping feature lets you simultaneously upload multiple chart of accounts mappings, simplifying how you connect Stripe’s default accounts to your General Ledger (GL) structure. By using a CSV file, you can create hundreds of mapping rules in a single operation, which:

- Eliminates the time-consuming manual creation of individual mappings.
- Ensures consistency across large product catalogs.
- Reduces repetitive work when adding new products or entities.

## Upload your mappings 

### Step 1: Access the bulk upload feature 

1. Go to Revenue **Recognition > Chart of Accounts**.
2. Click **Map chart of accounts**.
3. Select **Upload CSV** from the dropdown menu.
![Bulk Mapping Button](https://b.stripecdn.com/docs-statics-srv/assets/bulk-mapping-button.a572d189b131fa3195a40fc11f9f2d09.png)

### Step 2: Download and prepare the CSV template 

1. In the upload dialog, click **Download template**.
2. Open the template in a spreadsheet application.
3. Add your mappings.

Use the following columns when adding your mappings:

| CSV column | Description | Required or optional |
| --- | --- | --- |
| Stripe Account | The default [Stripe account](https://docs.stripe.com/revenue-recognition/chart-of-accounts.md#stripe-chart-of-accounts) in camel case that you want to override (“Revenue”, “AccountsReceivable”) | Required |
| General Ledger Account | The name of your GL account | Required |
| GL Account number | The number corresponding to the GL account | Optional |
| Effective Start Date | Start date (YYYY-MM-DD) | Required |
| Effective End Date | End date (YYYY-MM-DD) | Required |
| Product ID | Product IDs for products that you’ve configured in the Stripe Dashboard | Optional |
| Invoice Metadata Key and Invoice Metadata Value | Create a rule by selecting a key and adding a value. The keys are from metadata you created in past invoices.1 | Optional |
| Shipping Region Country and Shipping Region State | Specify the shipping region to map transactions. Only [ISO-compliant country and state codes](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) are supported. | Optional |
| Price | Price IDs for prices that you configured in the Stripe Dashboard | Optional |
| Credit note | The credit note line item description to map transactions to the relevant GL account. | Optional |
| Coupon | Coupon IDs for coupons that you configured in the Stripe Dashboard | Optional |
| External Payment Method ID | The ID of the [custom payment method type](https://docs.stripe.com/payments/payment-element/custom-payment-methods.md) (for example, `cpmt_123`). Use this column to match transactions by a specific custom payment method configured in Stripe. You can supply either this column or **External Payment Method Name**, but not both for the same row. | Optional |
| External Payment Method Name | The display name of the custom payment method (for example, `Cash` or `Check`). Use this column when you want to match transactions by payment method name rather than by a specific ID. | Optional |

If you don’t specify a condition (product, shipping region, or invoice metadata), the mapping applies to all transactions involving the configured Stripe account to the GL account.

### Step 3: Upload your CSV file 

After you complete these steps, the system starts processing your mappings:

1. In the upload dialog, click **Browse** or drag and drop your completed CSV file.
2. Review the file details.
3. Click **Upload**.
![Upload csv dialog](https://b.stripecdn.com/docs-statics-srv/assets/bulk-mapping-upload-csv.727ca270e3fe6017ee17eac969dc092e.png)

### Step 4: Monitor processing status 

After you upload your CSV, processing typically completes within minutes, depending on the file size. While the system processes your file, a progress notification banner appears in the Dashboard. When finished, the banner updates to show you the results. You can find the mapping on the **Accounts mapping** tab.

## Error handling 

If we can’t process a mapping, the system provides tools to identify and correct these issues.

### Understand error notifications 

Based on the processing results, you see one of these messages:

- **Complete success:** “[X] of [Y] mappings added successfully. Mappings will appear in your reports within 24 hours.”
- **Partial success:** “[X] of [Y] mappings added successfully. Mappings will appear in your reports within 24 hours.”
- **Complete failure:** “Review errors and re-upload the file.”
![Error banner](https://b.stripecdn.com/docs-statics-srv/assets/bulk-mapping-error-banner.1d513aaacfa9e838ee181d8f8347b03e.png)

### Review and fix errors 

1. For partial or failed uploads, click **Review errors** in the banner.
2. In the **File upload results** dialog, click **Download error report**.
3. The error report includes each failed mapping row with:

- The original row data.
- The specific error message explaining why the mapping failed.
![Review error dialog](https://b.stripecdn.com/docs-statics-srv/assets/bulk-mapping-review-errors.a652f4b5baca9543c73e143b149ad5bf.png)

### Reupload corrected mappings 

1. Fix the identified errors in your CSV file.
2. Return to **Map chart of accounts > Upload CSV**.
3. Upload your corrected file.
4. Monitor the processing status.

1 Don’t import any personally identifiable information (PII) or protected health information.
