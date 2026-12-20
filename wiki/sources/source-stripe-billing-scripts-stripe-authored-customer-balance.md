---
title: "Stripe-Authored Customer Balance Scripts for Subscription Invoices"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/stripe-authored/customer-balance"
raw_files:
  - "stripe-billing-scripts-stripe-authored-customer-balance-2026-11-07.md"
tags: [stripe, billing, scripts, customer-balance, subscriptions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes two prebuilt [[stripe-billing-scripts|Billing Scripts]] for applying invoice balances to subscription invoices. Standalone invoices are outside this scope. In preview, Stripe reserves the right to use standard functionality, pause subscription processing, or both if customization fails or causes harm (raw lines 7–13).

## Minimum amount before collection

Under **Billing customizations → Customer balance**, configure the threshold in the selected currency’s minor unit. Total owed is the invoice total plus the existing Customer balance. Below the threshold, Stripe adds the invoice amount to the Customer’s balance and the invoice has zero due. The combined amount carries to the next billing cycle. At or above the threshold, the full balance is applied and the guide describes collecting the resulting amount. The fixture carries forward a USD 20 invoice plus a USD 30 debit at a USD 100 threshold. It illustrates applying the debit when the invoice is USD 80 instead (raw lines 15–54).

## Maximum credit per invoice

Configure a maximum credit in the currency's smallest unit. The script limits how much invoice credit is applied, leaving any unused credit for future invoices. The example caps USD 150 of available credit at USD 100 on a USD 200 invoice and leaves USD 50 in credit. Use the invoice details and balance transaction after the billing cycle to check the application (raw lines 56–95).

## Related Pages

- [[stripe-billing-scripts]] — Billing Scripts catalog and application scope.
- [[stripe-customer-balance#Invoice Balance (Credit Balance)]] — Invoice balance and the separate manual open-invoice preview.
- [[source-stripe-billing-scripts-customer-balance]] — Custom balance application extension.
- [[source-stripe-billing-scripts-configure]] — Dashboard settings and version selection.

## Raw Sources

- [[raw/stripe-billing-scripts-stripe-authored-customer-balance-2026-11-07|Stripe guide captured November 7, 2026]]
