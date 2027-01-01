<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-12-16/subscription-invoice-revisions -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds support for revising subscription invoices

## What’s new

If your account is eligible for the public preview, you can revise finalized subscription invoices in the Dashboard and through the Invoices API.

## Impact

To create a draft revision through the API, pass the existing [from_invoice](https://docs.stripe.com/api/invoices/create.md?api-version=2026-12-16.preview#create_invoice-from_invoice) parameter when you create an invoice. If your API version already supports `from_invoice`, you don’t need to upgrade. See [Edit subscription invoices](https://docs.stripe.com/invoicing/invoice-edits.md#subscription-invoice-revisions) for eligibility and limitations.
