---
title: "PayPal · Zip · Check country, product limits and merchant category"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/zip/reference/supported-countries-payment-options"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/zip/reference/supported-countries-payment-options-2027-01-01.md"
tags: [paypal, apm, zip, eligibility, mcc, limits]
---

## Overview

PayPal’s limited-release Zip reference separates country and product checks from merchant eligibility. The US table gives transaction limits. The Australian table gives product minimums and credit limits that depend on creditworthiness (lines 16–44).

## Key takeaways

- In the US, Pay in 4 splits USD 35–1,500 into four interest-free payments over six weeks (lines 18, 25 and 34).
- Check both merchant category codes (MCCs) and prohibited business types. PayPal warns that further restrictions may apply (lines 46–112).

## Details

### Australia in AUD

| Product | Minimum amount | Credit limit |
| --- | ---: | ---: |
| Zip Pay | 0.01 | Up to 1,000 |
| Zip Plus | Unspecified | 2,000–4,000 |
| Zip Money | 0.01 | Up to 50,000 |

The dash for Zip Plus leaves its minimum unspecified. The credit limit column cannot establish an approved transaction amount (lines 38–44).

### Merchant exclusions

The 41 MCCs in the shared table for both countries are listed below. The raw table supplies the descriptions (lines 48–92).

- 5122, 5299, 5723, 5933, 5960, 5962, 5963, 5964, 5965, 5966, 5967, 5968, 5969, 5993
- 6010, 6011, 6012, 7800, 7802, 9311, 9950, 6050, 6051, 6211, 6300, 6381, 6529, 6530
- 6535, 6536, 6537, 6538, 6539, 6540, 6611, 6760, 7280, 7321, 7801, 9223, 9754

The guide also excludes unlicensed financial services, unregulated forex, gaming, adult businesses and cryptocurrency (lines 94–100). The Australian table lists 8398 (charity), 7995 (gambling), 6211 (forex/CFD), 6540 (stored value cards) and 5933 (pawn shops). The last three codes already appear in the shared list (lines 102–112).

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-zip]], [[paypal-apm]]
- [[source-paypal-portal-zip-overview|Zip markets and buyer flow]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/zip/reference/supported-countries-payment-options-2027-01-01|Zip · Check country, product limits and merchant category · January 1, 2027]] — PayPal Developer, limited release
