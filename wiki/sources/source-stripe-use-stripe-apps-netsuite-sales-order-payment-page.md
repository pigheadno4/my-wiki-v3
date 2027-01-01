---
title: "Stripe — NetSuite sales order payment page"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-netsuite]
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/sales-order-payment-page"
raw_files:
  - "stripe-use-stripe-apps-netsuite-sales-order-payment-page-2026-12-29.md"
---

## December 29, 2026 · NetSuite sales order payment page

The Stripe Connector for NetSuite generates a single-use Checkout link for customers to pay the full amount of an open sales order. The free payment-link flow ends when Stripe creates the payment. With payment sync, the connector attaches a customer deposit to the sales order and reconciles Stripe payouts in NetSuite.

- New sales orders receive links automatically in the **Stripe Payment Page** field. For orders created before connector installation, run a one-time backfill using the `Stripe Payment Page GUID Backfill` bundle, ID `581482`. Closed or cancelled orders display an unavailable message.
- **Stripe Authorize Only** places a temporary hold for the full amount on supported payment methods. Most cards support it, while bank-based methods such as ACH generally do not. Capture card payments before the seven-day authorization expires or the hold is released without charging the customer.
- Obtain explicit customer agreement before saving a payment method for future or off-session charges. Explain storage and use in Checkout and your terms of service.
- Before going live, test in a sandbox with a sales order greater than 0.50 USD. Verify `succeeded` in Stripe and, for the syncing flow, an attached NetSuite customer deposit, typically within 30 seconds.

Evidence — [[raw/stripe-use-stripe-apps-netsuite-sales-order-payment-page-2026-12-29|NetSuite sales order payment page, December 29]] · L9–37 How it works and free-flow boundary, L42–48 Payment page details, L52–60 Authorize only, L64–74 reconciliation, subsidiaries, currencies and payment methods, L78–82 saved payment methods and consent, L86–103 branding, link distribution and receipts, L107–116 sandbox payment and authorization tests.

## Related

[[stripe]] · [[stripe-netsuite]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-sales-order-payment-page-2026-12-29|December 29, 2026 · NetSuite sales order payment page]]

