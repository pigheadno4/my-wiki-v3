---
title: "Stripe — Send quotes"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/no-code/quotes"
raw_files:
  - "stripe-no-code-quotes-2026-11-07.md"
tags: [stripe, billing-quotes]
---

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

- [[raw/stripe-no-code-quotes-2026-11-07|no-code/quotes · 2026-11-07]]
