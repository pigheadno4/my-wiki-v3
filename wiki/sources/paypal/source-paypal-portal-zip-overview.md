---
title: "PayPal · Zip · Accept Zip payments"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/zip/overview"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/zip/overview-2027-01-01.md"
tags: [paypal, apm, zip, eligibility, settlement, refunds]
---

## Overview

The limited-release Zip overview distinguishes the buyer’s repayment schedule with Zip from merchant settlement through PayPal. The US product is Pay in 4. Australia offers several credit products (lines 16–27 and 64).

## Key takeaways

- Use Orders v2 and redirect the buyer to Zip. The guide lists US and Australian merchants and buyers, a verified PayPal Business account with completed KYC and merchant category restrictions (lines 70–78).
- The minimum is USD 35 in the US or AUD 0.01 in Australia. The overview lists full, partial and multiple refunds with no expiration (line 20).

## Details

### Approval, capture and settlement

The merchant or partner creates the order with Zip and receives an ID and redirect link. At Zip the buyer signs in, checks the terms and approves. PayPal captures the full amount automatically, redirects the buyer and sends a webhook. Confirm completion before fulfillment. The stated T+3 period applies to settlement in the merchant’s PayPal account (lines 32–64).

The buyer-flow illustration on line 68 shows a $36 purchase with four $9 installments and $9 due today. This illustrates one repayment schedule. The merchant receives the full payment through PayPal.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-zip]], [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/zip/overview-2027-01-01|Zip · Accept Zip payments · January 1, 2027]] — PayPal Developer, limited release
