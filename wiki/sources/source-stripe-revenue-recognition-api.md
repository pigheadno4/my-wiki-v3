---
title: "Stripe — Revenue Recognition API"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/api"
raw_files:
  - "stripe-revenue-recognition-api-2026-12-29.md"
  - "stripe-revenue-recognition-api-2026-11-07.md"
tags: [stripe, revenue-recognition-reports]
---

## December 29, 2026 · Revenue Recognition API

Stripe documents programmatic CSV retrieval for six Revenue Recognition debit and credit reports for accrual accounting. The December 29, 2026 guide describes the API as being in public preview and warns that data fields might change.

- All six `.1` report types require `interval_start` and `interval_end`. Optional filters vary by report type (L58–67).
- Fetch the report run using its `frr_` ID. Once `status` is `succeeded`, use the `file_` ID in `result.id` to download the CSV (L38–55).
- The optional `columns` parameter controls column selection and order. Entries in open accounting periods can change (L69–80).

On November 7, 2026, Stripe described the feature as beta (L20). On December 29, 2026, Stripe described it as public preview and retained the warning that data fields might change (L20). The retrieval example renamed `REPORT_RUN_OBJECT_ID` to `REPORT_RUN_ID`, with the same `frr_` identifier and download procedure in both captures (L38–55 in each). The reformatted parameter table preserves the same requirements and filters (November 7 L58–81, December 29 L58–67).

Evidence — [[raw/stripe-revenue-recognition-api-2026-12-29|Revenue Recognition API, December 29]] · December 29, 2026 L11–20 for report types and preview status, Download a report L22–56, Report Run Parameters L58–67 and Report Run Columns L69–195.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-revenue-recognition-api-2026-12-29|December 29, 2026 · Revenue Recognition API]]

- [[raw/stripe-revenue-recognition-api-2026-11-07|revenue-recognition/api · 2026-11-07]]
