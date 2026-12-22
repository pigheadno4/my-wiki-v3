---
title: "Stripe — Audit your numbers in Revenue Recognition"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/reports/audit-numbers"
raw_files:
  - "stripe-revenue-recognition-reports-audit-numbers-2026-11-07.md"
tags: [stripe, revenue-recognition-reports]
---

## Overview

The November 7, 2026 guide described how to trace Revenue Recognition report amounts to customers, transactions or invoices in the Stripe Dashboard and inspect account balances for individual records.

## Key takeaways and detail locators

- **Period summary** — Selecting a period showed activity during that period. Selecting an amount showed each customer’s total, and selecting a customer showed all their transactions for the period (L29–35).
- **Revenue waterfall** — A month-year date range showed how revenue was distributed across one or more accounting periods. Selecting an amount showed customer totals, and selecting a customer showed all their transactions for the selected dates (L37–43).
- **AR aging summary** — Selecting a time period showed unpaid invoice balances and how long they had been outstanding. An amount opened a customer or invoice list. Selecting a customer showed all their invoices for the specified period and age. Selecting an invoice opened its details (L45–49).
- **Account balances** — Each of the following views showed the total balance for each account and its details across accounting periods (L51–89).
  - For a customer, open **Customers**, select the customer and choose **View revenue recognition** under **Invoices** (L51–59).
  - For an invoice, open **Invoices**, select the invoice and scroll to **Accounting** (L61–69).
  - For an invoice line item, open the invoice and choose **View revenue recognition** from the line item’s overflow menu under **Summary** (L71–79).
  - For a payment, open **Payments**, select the payment and choose **View revenue recognition** from the overflow menu under **Payment breakdown** (L81–89).
- **App store records** — In **Period summary**, Apple subscribers appeared as customers on the **Customer** tab. Google orders appeared as invoices starting on the **Invoice** tab. The guide linked to the respective connector pages for further steps (L91–97).

## Related

- [[stripe]]
- [[stripe-revenue-recognition-reports]]

## Raw Sources

- [[raw/stripe-revenue-recognition-reports-audit-numbers-2026-11-07|revenue-recognition/reports/audit-numbers · 2026-11-07]]
