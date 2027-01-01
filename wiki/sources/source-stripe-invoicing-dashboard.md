---
title: "November 2026 Stripe Invoicing in Dashboard"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/dashboard"
raw_files:
  - "stripe-invoicing-dashboard-2026-12-29.md"
  - "stripe-invoicing-dashboard-2026-11-07.md"
tags: [stripe, invoicing, dashboard, receipts]
---

## December 29, 2026 · Use the Dashboard

Send the customer a receipt for proof of payment. The invoice PDF keeps the original amount due and due date after payment, while the hosted invoice page shows the current status and remaining balance.

- Select a Billing plan to start using Invoicing in the Dashboard. A new customer needs a name in the invoice editor. Email is optional there, but automatic receipt delivery requires the customer’s email and **Successful payments** enabled in Email settings.
- To correct an invoice, duplicate it, edit and send the copy, then void the incorrect original separately. Stripe excludes credit notes and deleted or archived products, prices, coupons, discounts and tax rates from the copy.

November 7, 2026 (lines 64–66) and December 29, 2026 (lines 64–66) both describe itemized receipts, automatic email conditions and receipt downloads after payment. December 29 adds guidance on the unchanged invoice PDF, the receipt as proof of payment and the hosted page for current balances (line 68). November 7 went directly to See also (line 68).

Evidence — [[raw/stripe-invoicing-dashboard-2026-12-29|Use the Dashboard, December 29]] · Create an invoice, lines 17–45. Modify an invoice, lines 49–53. Invoice receipts, lines 64–68.

Related — [[stripe]] · [[stripe-invoicing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-invoicing-dashboard-2026-12-29|December 29, 2026 · Use the Dashboard]]

- [[raw/stripe-invoicing-dashboard-2026-11-07|November 2026 Stripe Dashboard invoicing guide]]
