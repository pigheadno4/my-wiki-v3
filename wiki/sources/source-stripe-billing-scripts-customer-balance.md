---
title: "Stripe Billing Scripts for Subscription Invoice Balances"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/customer-balance"
raw_files:
  - "stripe-billing-scripts-customer-balance-2026-11-07.md"
tags: [stripe, billing, scripts, customer-balance, subscription-invoices]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide documents the [[stripe-billing-scripts|Customer Balance Application extension]] for subscription invoices. The script can select how much invoice balance to apply, including zero, partial application or a threshold. Standalone invoices are outside the extension. Invalid results, exceptions and timeouts fall back to standard functionality for the affected operation (raw lines 7–34 and 65–68).

## Method and validation

Implement `computeAppliedCustomerBalance` with invoice `totalAmount` and `customerBalance` inputs, your configuration and runtime context. Return `appliedCustomerBalance` with amount and currency on every call. Positive applies a debit, negative a credit, and zero applies no balance. The currency must match the invoice. A debit cannot exceed the available debit balance. A negative application is allowed only on a positive invoice and cannot exceed the invoice amount in magnitude. Stripe handles the corresponding balance adjustment (raw lines 181–235, 257–273 and 300–315).

When a customer balance application script is active and an invoice contains tiered items, the guide says both Invoice Line Items Update and Bulk Update return 4xx. The linked API pages give the separate endpoint descriptions (raw line 68).

## Threshold example

The fixture sums the invoice total and balance. Below the threshold it applies a credit equal to the invoice total and illustrates carrying the amount owed as a debit balance. At or above the threshold it returns the full balance. The introduction says the total must exceed the threshold, while the implementation includes equality. The prose asks you to check invoice, balance and threshold currencies, while the code’s explicit comparison checks threshold and invoice currencies only. Keep both distinctions when adapting the example (raw lines 70–72, 101–151 and 153–179).

## Related Pages

- [[stripe-billing-scripts]] — Script application and typed extensions.
- [[stripe-customer-balance#Invoice Balance (Credit Balance)]] — Standard invoice balance and the distinct manual credit preview.
- [[stripe-subscriptions-invoices#Adding charges to invoices]] — Subscription invoices.
- [[source-stripe-billing-scripts-stripe-authored-customer-balance]] — Prebuilt balance scripts.

## Related raw API references

- [[raw/stripe-api-invoice-line-item-update-2026-11-07|Invoice Line Item Update]]
- [[raw/stripe-api-invoice-line-item-invoices-update-lines-bulk-2026-11-07|Invoice Line Items Bulk Update]]

## Raw Sources

- [[raw/stripe-billing-scripts-customer-balance-2026-11-07|Stripe guide captured November 7, 2026]]
