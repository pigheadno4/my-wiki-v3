---
title: "November 2026 managing Stripe invoices in Dashboard"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/dashboard/manage-invoices"
raw_files:
  - "stripe-invoicing-dashboard-manage-invoices-2026-11-07.md"
tags: [stripe, invoicing, dashboard, invoice-items]
---

## November 2026 managing Stripe invoices in Dashboard

The November 7, 2026 guide describes the list and detail views in Dashboard. An open invoice can have a **Past due** or **Retrying** badge. For an open non-subscription invoice with a payment initiated but still pending, the list shows **Pending** and the details show **Open**. An Organization can list invoices across accounts and filter by account. Creating or analyzing invoices requires the individual account context (raw lines 5–13).

### Filter, export and download

Filter by tab or chip, choose displayed columns, and export all invoices or a subset to CSV. The guide separately points to [Sigma](https://docs.stripe.com/data/how-sigma-works.md) and [tax data exports](https://docs.stripe.com/tax/tax-rates.md#data-exports). The list's **Download PDF** action generates a receipt PDF when the customer paid the invoice. For other statuses the guide describes an invoice PDF. For the original PDF of a paid invoice, open its [Invoice details page](https://docs.stripe.com/invoicing/dashboard/manage-invoices.md#invoice-details-page). The overflow menu also offers duplication, draft deletion and customer lookup (raw lines 15–25).

### Edit and invoice pending items

Opening a non-subscription draft launches the invoice editor. Other actions, including resending or downloading a receipt, depend on status. This Dashboard guide says the due date cannot change after finalization and directs readers to void the original and send a new invoice. See the separately scoped finalized subscription invoice preview below (raw lines 27–31).

Unattached invoice items appear as **Pending invoice items** on the customer's Dashboard page. Add another item there or choose **Invoice now** to invoice the listed items. The dialog offers charging the default source or emailing the invoice, with an option to calculate tax automatically (raw lines 33–37).

## Related Pages

- [[stripe]] and [[stripe-index#api/invoices|Stripe Invoices API index]]
- [[source-stripe-api-invoices#Overview|Invoices API overview]]
- [[source-stripe-invoicing-dashboard#November 2026 Stripe Invoicing in Dashboard|Dashboard invoice creation and receipts]]
- [[source-stripe-subscriptions-invoices#Finalized-invoice editing preview (2026-11-07)|Separate finalized subscription invoice editing preview]] and [[source-stripe-subscriptions-invoices#Draft window usage|Draft subscription invoice items]]
- [Hosted invoice page](https://docs.stripe.com/invoicing/hosted-invoice-page.md)

## Raw Sources

- [[raw/stripe-invoicing-dashboard-manage-invoices-2026-11-07|November 2026 Stripe Dashboard invoice management guide]]
