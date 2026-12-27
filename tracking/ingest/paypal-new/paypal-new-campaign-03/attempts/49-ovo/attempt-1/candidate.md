---
title: "PayPal developer portal · OVO"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/ovo"
raw_files:
  - "paypal-new/ovo-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

OVO is a push wallet for Indonesian ecommerce payers and sellers in the countries listed on line 26. Payments use IDR and `CAPTURE` intent, with USD settlement at T+3. Lines 25–35 list eligibility, required payer details and integration options through Orders v2 or the JavaScript SDK. Vaulting, one-click checkout and subscriptions are unavailable.

The payer approves each payment off-site in OVO. PayPal captures automatically. Confirm the outcome asynchronously on your server from the authoritative `PAYMENT.CAPTURE.COMPLETED` or `PAYMENT.CAPTURE.DECLINED` webhook, without relying on a return URL (lines 45–53, 65). The guide calls payment final upon approval but also documents capture failure. PayPal refunds, disputes and chargebacks are unsupported. Handle returns separately (lines 55–61).

## Integration detail

Before the payer approves in OVO, the create order response returns `PAYER_ACTION_REQUIRED` and a `payer-action` link (line 45).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/ovo-2026-12-26|December 26, 2026 website snapshot]]
