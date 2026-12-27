---
title: "PayPal developer portal · FXaaS currency codes"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/v5/checkout/fx/currency-codes"
raw_files:
  - "paypal-new/v5/checkout/fx/currency-codes-2026-12-26.md"
  - "paypal-new/v5/checkout/fx/currency-codes-2026-07-15.md"
tags: [paypal, fxaas]
---

## Overview

For FXaaS Currency Exchange v2 requests, look up presentment `quote_currency` values on lines 17–131 and settlement `base_currency` values for Create Exchange Rate Quote on lines 139–168. Both tables flag currencies that allow no fractions.

- `BRL`, `CNY` and `MYR` require in-country PayPal accounts for payment or settlement. For settlement accounts outside the country, PayPal converts funds to the account’s primary currency at a rate including a spread or fee (lines 172–176).
- `MGA` requires two decimals and multiples of 0.20. PayPal rounds nonconforming amounts to the nearest multiple (lines 79, 137).
- From January 1, 2026, `BGN` is unsupported for authorization or settlement. Use `EUR` for Bulgaria (line 133). The settlement table lists `EURO`, contradicting the three-character specification and warning (lines 141, 151).

## Changes since July 15, 2026

December lines 5–15 replace July line 5’s generic reference heading with an FXaaS title, description and instructions for selecting codes. July lines 125–129, 133–143 and 164–168 and December lines 133–137, 141–151 and 172–176 retain the Bulgaria warning, conflicting Euro code, MGA rounding rules and account restrictions despite wording changes.

## Related

- Company [[paypal]]
- Topic [[paypal-fxaas]]

## Raw Sources

- [[raw/paypal-new/v5/checkout/fx/currency-codes-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/v5/checkout/fx/currency-codes-2026-07-15|July 15, 2026 comparison snapshot]]
