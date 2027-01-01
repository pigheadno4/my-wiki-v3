---
title: "PayPal · Zip · Interpret Zip cancellation error codes"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/zip/reference/error-codes"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/zip/reference/error-codes-2027-01-01.md"
tags: [paypal, apm, zip, errors, limits, redirect]
---

## Overview

The Zip reference lists cancellation diagnostics passed to the merchant as query parameters. The example pairs `errorcode` and `token`. Query parameters are case-insensitive (lines 16–18).

## Key takeaways

- For `REQUIRED_PARAMETER_FOR_PAYMENT_SOURCE` check the reported field path, including `/payment_source/zip/phone` or `/purchase_units/0/invoice_id`. `UNPROCESSABLE_ENTITY` covers semantic or business validation failures (lines 22–23).
- `payee_not_enabled_for_payment_method` points to seller activation. `session_timeout` means the 10-minute US or 168-hour Australian session expired (lines 24 and 31).

## Details

| Code | Interpretation in the Zip table, lines 25–33 |
| --- | --- |
| `min_amount_required_by_payment_method` | Below USD 35 in the US or AUD 0.01 in Australia. |
| `max_amount_exceeded_by_payment_method` | Over USD 1,500 for US Pay in 4 or AUD 50,000 for Australian Zip Money. |
| `currency_not_supported_by_payment_method` | Check for USD or AUD. |
| `country_not_supported_by_payment_method` | Check for US or AU. |
| `declined_by_payment_method` | Zip declined initiation. |
| `payment_method_error` | The payment method declined initiation. |
| `internal_server_error` | Internal processing, database, timeout or unknown failure. |
| `payment_error` | Remaining errors. |

The [[source-paypal-portal-zip-supported-countries-payment-options|product table]] labels the Australian figures as credit limits and leaves the Zip Plus minimum blank. Do not infer a universal AUD 50,000 ceiling or a guaranteed minimum for every Australian product from this error table.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-zip]], [[paypal-apm]]
- [[source-paypal-portal-zip-create-order|Mandatory fields]] and [[source-paypal-portal-zip-handle-errors|failure webhooks]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/zip/reference/error-codes-2027-01-01|Zip · Interpret Zip cancellation error codes · January 1, 2027]] — PayPal Developer, limited release
