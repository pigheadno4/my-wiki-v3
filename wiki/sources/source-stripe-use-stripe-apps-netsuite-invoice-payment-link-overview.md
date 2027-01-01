---
title: "Stripe — NetSuite invoice payment link"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/invoice-payment-link/overview"
raw_files:
  - "stripe-use-stripe-apps-netsuite-invoice-payment-link-overview-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## Overview

The November 7, 2026 overview described the free, self-serve Stripe Connector for NetSuite, which generated a payment link for each invoice so customers could pay through Stripe Checkout without syncing payments or other data to NetSuite (L9–L11).

## Key takeaways and detail locators

- NetSuite automatically generated the link when it created the invoice. The business could send the link automatically or manually. After the customer submitted payment through Checkout, Stripe sent the payout to the business’s bank account (L16–L19).
- Businesses could customize the link in the Stripe Dashboard and include it in NetSuite email templates, invoice PDFs or manual communications (L22–L28).
- For automatic Stripe receipts, the connector supplied the invoice ID and NetSuite customer email. To send customized receipts through NetSuite, the business had to disable email receipts in the Stripe Dashboard and then configure a NetSuite workflow (L30–L36).
- The link displayed the NetSuite invoice currency, which Stripe used to create the payment. Presentment currencies depended on regional support. Customers could use payment methods the business enabled in the Dashboard, subject to regional support (L9, L38–L42).
- The paid, full connector could sync Stripe activity, including payments, invoices and refunds, automate recording Stripe payouts as NetSuite deposits, and calculate fees and currency conversion (L44–L52).

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-invoice-payment-link-overview-2026-11-07|use-stripe-apps/netsuite/invoice-payment-link/overview · 2026-11-07]]
