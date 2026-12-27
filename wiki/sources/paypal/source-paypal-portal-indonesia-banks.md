---
title: "PayPal developer portal · Indonesia Banks"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/indonesia-banks"
raw_files:
  - "paypal-new/indonesia-banks-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Indonesia Banks is an IDR push bank transfer for payers in Indonesia and sellers in the countries listed on line 29. The guide lists Orders v2 and the JavaScript SDK, redirect authentication, `CAPTURE` intent and USD settlement at T+3 (lines 28–36).

Each payment requires a new virtual account number. The payer pays through internet banking or at a participating ATM. PayPal captures automatically. `PAYER_ACTION_REQUIRED` means unpaid. Use the authoritative `PAYMENT.CAPTURE.COMPLETED` or `PAYMENT.CAPTURE.DECLINED` webhook to determine the outcome asynchronously, without relying on a return URL (lines 49–57).

Vaulting, one-click checkout and subscriptions are unavailable. Payments are final, with no PayPal refunds, disputes or chargebacks. Handle returns separately (lines 41, 61–65).

## Integration detail

The December eligibility table requires the payer's country code, email address, full name and phone number (line 36).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/indonesia-banks-2026-12-26|December 26, 2026 website snapshot]]
