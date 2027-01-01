---
title: "November 2026 Hosted Invoice Page scheduled payments"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/hosted-invoice-page/scheduled-payments"
raw_files:
  - "stripe-invoicing-hosted-invoice-page-scheduled-payments-2026-11-07.md"
tags: [stripe, invoicing, hosted-invoice-page, scheduled-payments]
---

## November 2026 Hosted Invoice Page scheduled payments

The November 7, 2026 guide scopes customer-scheduled Hosted Invoice Page payments to the US. Enable or disable the feature in the Dashboard Invoice template, including for outstanding invoices. The guide excludes an API toggle and a webhook for the scheduling action. The Invoices list shows **Scheduled**, with a badge tooltip for the scheduled and estimated delivery dates (raw lines 5–23).

### Eligible invoices and payment dates

The feature is available for `collection_method=send_invoice` and credit cards only. Apple Pay and Google Pay are excluded. International cards might be declined when step-up authentication is required, in which case the guide says Stripe emails the customer (raw lines 51–65).

Customers cannot schedule when an invoice is due today, due tomorrow or already past due. The selected payment date must be less than 60 days away. For an eligible invoice, the customer can still choose a date past its due date and is warned when delivery is estimated to occur after that date. The feature list says customers can edit or cancel before the due date, while the opening broadly describes updating the date or method “at any time.” The capture leaves the later editing limit unresolved (raw lines 9, 25–38 and 67–71).

### Notifications and estimated delivery

Stripe describes emails at scheduling and three days before initiation, each with the hosted invoice link. A customer without an email address receives no reminders. The guide describes a receipt email after initiation and configurable failure and card-expiry notifications. Its estimated delivery date does not establish settlement (raw lines 23–32 and 40–49).

## Related Pages

- [[stripe]] and [[stripe-index#api/invoices|Stripe Invoices API index]]
- [[source-stripe-billing-collection-method#`send_invoice` due dates|Invoice collection due dates]]
- [[source-stripe-invoicing-hosted-invoice-page#November 2026 Stripe Hosted Invoice Page|Hosted Invoice Page]]
- [[source-stripe-invoicing-link#Hosted URL and Invoice Status|Hosted URL and invoice state]]
- [[source-stripe-invoicing-dashboard#November 2026 Stripe Invoicing in Dashboard|Dashboard invoice management]] and [invoice reminders](https://docs.stripe.com/invoicing/send-email.md)

## Raw Sources

- [[raw/stripe-invoicing-hosted-invoice-page-scheduled-payments-2026-11-07|November 2026 Hosted Invoice Page scheduled payment guide]]
