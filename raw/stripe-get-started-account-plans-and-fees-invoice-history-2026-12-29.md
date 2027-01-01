<!-- Source URL: https://docs.stripe.com/get-started/account/plans-and-fees/invoice-history -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Invoice history

View and download invoices and credit notes that Stripe issues to your account.

Invoice history shows invoices and credit notes that Stripe issues to your account for Stripe fees and applicable taxes. Find a document by its invoice name, invoice number, billing period, creation date, or status. You can also download the available file. It doesn’t include invoices that you create and send to customers through Stripe Invoicing.

## View your invoice history

To view your documents:

1. Sign in to the [Stripe Dashboard](https://dashboard.stripe.com).
2. Open **Settings**.
3. Go to **Plans and fees**.
4. Select **Invoice history**.

The documents available to you depend on your account, business location, products, and billing activity.

### View invoice history for accounts in an organization

In the Stripe Dashboard, switch to your organization and go to **Organization settings** > **Plans and fees** > **Invoice history**. In **Account**, select one account at a time to view the invoices and credit notes Stripe issued to that account.

## Document types

Depending on your account, Invoice history can include:

- **Invoice from Stripe**: A bill for Stripe products or services that Stripe invoices directly to your account.
- **Tax invoice**: A document that records Stripe fees and applicable taxes for a billing period. The exact document name can vary by location.
- **Credit note**: A document that reduces or corrects an amount on a previously issued invoice from Stripe or tax invoice. Each credit note references the original invoice. It remains a separate billing document with its own document number and issue date.

## Find a document

Use the following columns to identify the document you need:

| Column | Description |
| --- | --- |
| Invoice name | The name Stripe assigns to the invoice or credit note. |
| Invoice number | The unique number assigned to the document. |
| Billing period | The period covered by the document. Some documents might not have a billing period. |
| Created | The date Stripe issued the document. |
| Status | The document’s current status. Available statuses depend on the document type, such as `Open`, `Open - Past due`, or `Paid` for invoices and `Issued` or `Void` for credit notes. |

## Download a document

From [Invoice history](https://dashboard.stripe.com/settings/plans-and-fees/invoice-history), open the action menu for a document and select **Download**.

Available formats vary by document type and location. You might also receive regional tax documents through a country-specific electronic invoicing channel.

## When documents become available

You can see Stripe-issued billing documents in Invoice history after Stripe issues them. Timing depends on your invoicing schedule. Monthly tax invoices are [generally available](https://support.stripe.com/questions/download-tax-invoices-for-stripe-fees) by the 10th day of the following month.

Stripe might not issue a tax invoice for a period if:

- Stripe didn’t charge applicable tax during the period.
- Required business or tax information is missing.
- Your account or location isn’t eligible for that document type.

Keep your legal business address and tax details up to date so Stripe can calculate taxes and generate the appropriate documents.

## Invoice history and the Fees report

Invoice history contains Stripe-issued billing documents. Use the Fees report for detailed fee activity and transaction-level reconciliation.

The Fees report can include individual fee amounts, taxes, currencies, products, originating transactions, fee credits, and settlement methods. Use the **Invoice** filter in the All fees report to narrow fee activity to a specific invoice. Reconcile the filtered results with the corresponding document in Invoice history. The report isn’t a PDF invoice or receipt, and its totals might not map one-to-one to a single billing document. Refer to your Stripe-issued billing document for charged Stripe fees.

## If you can’t find a document

Check the following:

- You’re viewing the correct Stripe account.
- Stripe has issued the expected document and the relevant billing period has ended.
- Your legal business address and tax details are complete and current.
- Stripe charged applicable tax during the period, if you’re looking for a tax invoice.
- Your account and business location are eligible for the document type.
- Your negotiated pricing contract, if applicable, specifies how and when Stripe charges fees.

If you still can’t find an expected document, [contact Stripe Support](https://support.stripe.com/contact) and provide the account, billing period, and document type you’re looking for.

## See also

- [Fees report](https://docs.stripe.com/reports/all-fees.md)
- [Stripe fee credits](https://docs.stripe.com/stripe-fee-credits.md)
- [Global taxation of Stripe fees](https://support.stripe.com/questions/global-taxation-of-stripe-fees)
