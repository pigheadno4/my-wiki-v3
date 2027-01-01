---
title: "November 2026 Stripe Invoicing in Dashboard"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/dashboard"
raw_files:
  - "stripe-invoicing-dashboard-2026-11-07.md"
tags: [stripe, invoicing, dashboard, receipts]
---

## November 2026 Stripe Invoicing in Dashboard

The November 7, 2026 guide starts by selecting a Billing plan, then opening **Create Invoice** from the Dashboard Invoices page. Exiting the editor saves a draft. Select an existing customer or enter a name for a new one. A new customer's email and other details are optional in this editor. Add one-time items or create reusable products, with quantities and prices. The editor also offers currency and tax rendering, line taxes, coupons or supply dates, a memo, and custom fields (raw lines 5–29 and 43–45).

- [[source-stripe-api-customers-object#November 2026 Invoicing customer profiles]] — The separate Customers-page Add dialog asks for both the name and account email.

### Delivery and scheduling

Choose immediate charging of a payment method on file, manual sharing of a payment link after confirmation, Stripe email with PDF and link, or Stripe email with the PDF only. Depending on the chosen delivery option, the editor can schedule sending, charging or finalization. Review the invoice and optional additional recipients before sending (raw lines 31–45).

### Correct or duplicate an invoice

A Dashboard duplicate omits credit notes and deleted or archived products, prices, coupons, discounts and tax rates. The guide advises correcting and sending the duplicate and separately voiding the incorrect original. Open invoices have a separate **More** > **Change Invoice Status** action. The guide leaves exact transition eligibility to the invoice lifecycle (raw lines 47–56).

### Invoice receipts

Stripe creates itemized receipts for invoice and subscription payments, including line items, discounts and taxes. Automatic receipt email requires **Successful payments** enabled in Email settings and an email address on the customer. The paid hosted invoice page offers a downloadable receipt. Invoice details offers manual sending, and Branding settings offers a test receipt (raw lines 62–66).

## Related Pages

- [[stripe]] and [[stripe-index#api/invoices|Stripe Invoices API index]]
- [[source-stripe-api-invoices-create#Related|Programmatic Invoice Create]] and [Invoicing API integration](https://docs.stripe.com/invoicing/integration.md)
- [[source-stripe-invoicing-customize#November 2026 Stripe invoice customization|Invoice customization]] and [scheduled finalization](https://docs.stripe.com/invoicing/scheduled-finalization.md)
- [Hosted invoice page](https://docs.stripe.com/invoicing/hosted-invoice-page.md), [email reminders](https://docs.stripe.com/invoicing/send-email.md) and [email receipts](https://docs.stripe.com/receipts.md)

## Raw Sources

- [[raw/stripe-invoicing-dashboard-2026-11-07|November 2026 Stripe Dashboard invoicing guide]]
