---
title: "Stripe — Bulk account mapping"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/chart-of-accounts/bulk-account-mappings"
raw_files:
  - "stripe-revenue-recognition-chart-of-accounts-bulk-account-mappings-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 Revenue Recognition guide described how to upload hundreds of rules in one CSV to map default Stripe accounts to general ledger accounts, monitor processing and correct failed mappings.

## Key takeaways and detail locators

- The Dashboard path was **Revenue Recognition > Chart of Accounts > Map chart of accounts > Upload CSV**. The upload dialog provided a downloadable template. (L19–28)
- Each row required a default Stripe account in camel case, a general ledger account name and effective start and end dates in `YYYY-MM-DD` format. The GL account number was optional. (L32–38)
- Optional matching fields covered product, price and coupon IDs, invoice metadata, shipping region, credit note line item description and custom payment method. Invoice metadata keys came from past invoices. Shipping regions required ISO-compliant country and state codes. A row could specify a custom payment method ID or display name, never both. (L39–46)
- The guide said that without a condition, the mapping applied to all transactions involving the configured Stripe account. It named only product, shipping region and invoice metadata in that statement. (L48)
- The invoice metadata footnote prohibited importing personally identifiable information or protected health information. (L40, L93)
- Processing typically took minutes depending on file size. A Dashboard banner showed progress and results, and mappings appeared on the **Accounts mapping** tab. Both complete and partial success notifications said added mappings would appear in reports within 24 hours. (L59–73)
- For partial or failed uploads, **Review errors** led to a downloadable report containing each failed row’s original data and error message. The guide directed users to correct the CSV, upload it again and monitor processing. It did not specify how reuploading previously successful rows would affect those mappings. (L76–91)

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-chart-of-accounts-bulk-account-mappings-2026-11-07|revenue-recognition/chart-of-accounts/bulk-account-mappings · 2026-11-07]]
