---
title: "Stripe Billing Scripts for Subscription Invoice Balances"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/customer-balance"
raw_files:
  - "stripe-billing-scripts-customer-balance-2026-12-29.md"
  - "stripe-billing-scripts-customer-balance-2026-11-07.md"
tags: [stripe, billing, scripts, customer-balance, subscription-invoices]
---

## December 29, 2026 · Apply custom balances to subscription invoices

A Stripe Billing script can apply all, part or none of a customer’s balance to a subscription invoice. Stripe adjusts the customer balance automatically. Standalone invoices are unaffected.

Follow the prorations walkthrough with `billing.customer_balance_application` and skip its signup form for this public preview. Verify your configuration and script, exclude proprietary or confidential information and malicious code, and test in a sandbox before production.

- Return `appliedCustomerBalance` with an amount in the currency’s smallest unit and the invoice currency on every call. A positive debit cannot exceed the available debit balance. A negative credit requires a positive invoice and cannot exceed its total in magnitude. Zero applies no balance.
- Invalid results, exceptions and timeouts restore standard behavior for the affected operation. With the script active on the account, Invoice Line Items Update and Bulk Update return `4xx` for invoices containing tiered pricing.

> [!warning] Contradiction
> The threshold example says the total must exceed the minimum, but the code applies the full balance at equality too. The guidance checks invoice, balance and threshold currencies, while the example code compares only threshold and invoice currencies (lines 72, 108–140 and 149–152).

On November 7, 2026, the guide directed authors to reuse the prorations walkthrough (line 47). On December 29, 2026, it specified `billing.customer_balance_application` and said to skip the prorations signup form because this public preview requires no access request (line 47). December also explains how the existing `@displayName` comment labels a Dashboard field (November lines 85–88, December lines 74 and 87–90). Subscription scope, tiered-item restrictions and validation rules stayed the same (November lines 65–68 and 300–307, December lines 65–68 and 302–309).

Evidence — [[raw/stripe-billing-scripts-customer-balance-2026-12-29|Apply custom balances to subscription invoices, December 29]] · December 29, 2026, lines 19–23, 43–68, 70–152, 183–206, 234–237, 259–275 and 293–309.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-billing-scripts-customer-balance-2026-12-29|December 29, 2026 · Apply custom balances to subscription invoices]]

- [[raw/stripe-billing-scripts-customer-balance-2026-11-07|Stripe guide captured November 7, 2026]]
