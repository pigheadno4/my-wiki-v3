---
title: "Stripe — Send quotes"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/no-code/quotes"
raw_files:
  - "stripe-no-code-quotes-2026-12-29.md"
  - "stripe-no-code-quotes-2026-11-07.md"
tags: [stripe, billing-quotes]
---

## December 29, 2026 · Send quotes

Create a Dashboard quote with a Stripe account, finalize it and email the PDF for review, then convert the `open` quote after customer agreement to record acceptance and create an invoice, subscription or subscription schedule. You can test in a sandbox, but finalizing, downloading or accepting live-mode quotes for one-time invoices through the Dashboard or API requires Invoicing Plus, while Stripe Billing includes live-mode subscription quotes (Renegotiate a quote, December 29, 2026, line 11).

- Apply optional coupons in draft and check currency, product eligibility and duration. Tax is optional. If adding tax, choose automatic or manual tax before finalization, never both. Set up Stripe Tax for automatic collection and correct the address if Stripe cannot determine the customer’s location. Manual defaults cover only items without their own rates. Match the price’s tax behavior to whether the manual rate includes or excludes tax.
- Only quotes with exclusively one-time prices produce a one-off draft invoice. Any recurring price requires the subscription path. An immediate start creates a subscription and a draft invoice with automatic finalization enabled. Timing depends on invoice settings and webhook responses. Trials start in `trialing`. A future start creates a subscription schedule.

On November 7, 2026, the guide said the preview showed the generated number and the subscription steps called finalization acceptance despite requiring customer agreement before conversion. Immediate starts were described as active with invoice finalization in 1 hour (lines 29–35, 39–43, 55–65). On December 29, 2026, draft previews use a placeholder, finalization assigns the number and conversion after agreement marks the `open` quote accepted. The guide adds checks for optional coupons and tax, identifies future starts as schedules, distinguishes trials and ties invoice finalization timing to settings and webhook responses (lines 21–46, 50–60, 70–76).

Evidence — [[raw/stripe-no-code-quotes-2026-12-29|Send quotes, December 29]] · Create a quote, lines 21–46. Download a quote PDF, lines 50–56. Mark a quote as accepted, lines 58–76.

Related December 29 guidance — [[source-stripe-quotes-clone#December 29, 2026 · Renegotiate a quote|Renegotiate a quote]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 no-code Dashboard guide explains how to create a price estimate, email the finalized PDF for customer review and convert an accepted quote into a one-off invoice or subscription. A Stripe account is required. Any recurring price requires the subscription conversion path.

## Key takeaways and detail locators

- **Send quotes** — A quote can combine one-time and recurring line items, discounts and taxes.
- **Create a quote** — In the Dashboard, open Billing and choose **Quick actions** > **Create quote**. For a new customer, enter at least **Name** and **Account email**. Add or select a product, choose an expiration date and finalize the quote. Download the PDF from the quote details page and send it from an external email address for customer review.
- **Mark a quote as accepted** — Wait for customer acceptance before converting the quote to bill the customer. Only quotes containing exclusively one-time prices can become one-off invoices. A mixed quote must follow the subscription path.
- **Convert a quote to an invoice** — Conversion marks the quote as accepted and creates a draft invoice. Edit the draft as needed, then email the invoice or automatically charge the customer.
- **Convert a quote to a subscription** — Select a customer and a product with a recurring price. Choose an immediate or scheduled start, finalize the quote, select **Convert to subscription**, review or modify the subscription details and click **Create subscription**.

> [!WARNING]
> **Convert a quote to a subscription** says finalizing the quote marks it **Accepted**. **Create a quote** places finalization before customer review, and **Mark a quote as accepted** directs the seller to convert only after customer acceptance. The guide does not reconcile these sequences. Do not treat finalization alone as evidence of customer consent.

- **Convert a quote to a subscription** — For an immediate start, Stripe creates an active subscription and a draft invoice for the initial payment. Stripe automatically finalizes that invoice in one hour. Otherwise, the subscription begins on the scheduled start date. Payment terms determine whether Stripe charges the payment method on file or sends an invoice.

## Related

- [[stripe]]
- [[stripe-billing-quotes]]

## Raw Sources

- [[raw/stripe-no-code-quotes-2026-12-29|December 29, 2026 · Send quotes]]

- [[raw/stripe-no-code-quotes-2026-11-07|no-code/quotes · 2026-11-07]]
