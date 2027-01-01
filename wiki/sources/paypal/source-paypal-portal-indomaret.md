---
title: "PayPal developer portal · Indomaret cash payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/indomaret"
raw_files:
  - "paypal-new/indomaret-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Indomaret lets Indonesian payers pay cash in store for online purchases from sellers in Australia, Canada, Mexico or the United States. Payments require `IDR` and `CAPTURE` intent, with `USD` settlement at T+3. Lines 25–37 list required payer details, Orders v2 API and JavaScript SDK options, and restrictions on vaulting, one-click checkout and subscriptions. Each payment requires a new code.

PayPal captures when the payer pays in store. Use the asynchronous webhook, not a return URL, to confirm the result. Lines 45–53 distinguish unpaid `PAYER_ACTION_REQUIRED` orders from `PAYMENT.CAPTURE.COMPLETED` and `PAYMENT.CAPTURE.DECLINED`. Payments are final. PayPal refunds, disputes and chargebacks are unsupported. Handle returns separately.

## Integration detail

The Orders v2 API integration route calls for confirming payment on the seller’s server. The JavaScript SDK route covers rendering the Indomaret button and payment field at checkout (December lines 65–66).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/indomaret-2026-12-26|December 26, 2026 website snapshot]]
