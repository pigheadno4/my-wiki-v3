---
title: "Stripe — Stripe Tax for QuickBooks Online"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-tax]
canonical_url: "https://docs.stripe.com/use-stripe-apps/quickbooks"
raw_files:
  - "stripe-use-stripe-apps-quickbooks-2026-12-29.md"
---

## December 29, 2026 · Stripe Tax for QuickBooks Online

The December 29, 2026 guide describes the private-preview Stripe Tax connector for QuickBooks Online. Stripe Tax calculates and writes back line-item tax when you create or update invoices and refund receipts, then records the tax transaction when you email the document from QuickBooks.

- Obtain preview access, enable QuickBooks Online sales tax and confirm Stripe Dashboard permissions to write tax transactions and manage API keys. Configure your Stripe Tax origin address and registrations. Enter a business name for every QuickBooks customer and a shipping or billing address for each customer you invoice. QuickBooks does not require a tax agency for this setup.
- Mark all products taxable in QuickBooks. Stripe Tax maps the sales tax category to a product tax code. You can override it through Product > Basic info > Category. Without a mapping, Stripe Tax uses your default product tax code. It uses the document’s shipping address with billing as fallback and adds tax to tax-exclusive prices. Mark exempt customers as tax exempt in QuickBooks.
- Connect through Stripe Dashboard Tax overview, authorize the QuickBooks account, verify the displayed Stripe account and select Create connection.
- Select Automatic Calculation, save without sending, wait a few seconds, refresh and verify the tax before emailing either document from QuickBooks. For refunds, first email the original invoice, use its Refund quick action and preserve the original-invoice reference note exactly. Changing or removing the note prevents refund matching and recording.

Evidence — [[raw/stripe-use-stripe-apps-quickbooks-2026-12-29|Stripe Tax for QuickBooks Online, December 29]] · December 29, 2026, lines 5–23 for connector scope and preview access, 25–34 for prerequisites, 36–44 for product mapping and overrides, 46–51 for connection authorization, 53–64 for calculation and sending rules, 66–74 for invoices, 76–88 for refund receipts and reference-note restrictions, 90–92 for exemptions and 94–99 for deleting the connection.

## Related

[[stripe]] · [[stripe-tax]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-quickbooks-2026-12-29|December 29, 2026 · Stripe Tax for QuickBooks Online]]

