---
title: "Stripe — Revenue Recognition API"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/api"
raw_files:
  - "stripe-revenue-recognition-api-2026-11-07.md"
tags: [stripe, revenue-recognition-reports]
---

## Overview

The November 7, 2026 guide documented beta API access to six Revenue Recognition debit and credit reports for accrual accounting. It described how to create a report run, retrieve its CSV and customize the output. Stripe warned that the data fields might change.

## Key takeaways and detail locators

- All six reports required `interval_start` and `interval_end` and accepted optional `decimal_format`. The guide listed no additional filters for `revenue_recognition.debit_credit_summary.1` or `revenue_recognition.debit_credit_by_customer.1` (L58–63, L70–71).
- `revenue_recognition.debit_credit_by_price.1` and `revenue_recognition.debit_credit_by_product.1` also accepted an optional `customer` filter (L64–69).
- `revenue_recognition.debit_credit_by_invoice.1` and `revenue_recognition.debit_credit_by_invoice_line_item.1` also accepted optional `customer`, `invoice` and `invoice_line_item` filters (L72–81).
- The May 2025 summary example created a run at `/v1/reporting/report_runs` with May 1 and June 1, 2025 as the interval boundaries. It fetched the run by its `frr_` ID and, once `status` was `succeeded`, used the `file_` ID from `result.id` to download the CSV from `https://files.stripe.com/v1/files/{{REPORT_RUN_RESULT_ID}}/contents`. The example authenticated each request with a secret key (L24–56).
- The optional `columns` parameter controlled column selection and order. All six reports defaulted to the accounting period, open accounting period, three-letter currency code, debited and credited accounts, and amount change in major currency units. Entries in open periods could change. General ledger codes were optional. The price, product and customer reports each included their respective grouping ID by default (L83–148, L154–165, L185–196).
- Both invoice reports also defaulted to `transaction_model_id`, which could identify an invoice, invoice line item, invoice item or charge, and `booked_date`, the date the entry was added to the books. Related object IDs and customer-facing presentment currency and amount were optional. Only the by-invoice table listed `invoice_number` (L150–209).
- In both invoice reports, `invoice_id` was `null` for standalone charges or invoice items without an associated invoice. The same rule applied to `price_id` when there was no associated price (L166–171, L197–201).

## Related

- [[stripe]]
- [[stripe-revenue-recognition-reports]]

## Raw Sources

- [[raw/stripe-revenue-recognition-api-2026-11-07|revenue-recognition/api · 2026-11-07]]
