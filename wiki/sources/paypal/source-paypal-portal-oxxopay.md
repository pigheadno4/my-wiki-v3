---
title: "PayPal developer portal · OxxoPay"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/oxxopay"
raw_files:
  - "paypal-new/oxxopay-2026-12-26.md"
  - "paypal-new/oxxo-2026-07-15.md"
tags: [paypal, apm]
---

## Overview

OxxoPay lets Mexican payers pay cash at OXXO stores for online purchases from Australian, Canadian, Mexican or US sellers. Orders v2 API and JavaScript SDK integrations support `CAPTURE` only, one purchase unit and MXN 1.00–10,000.00. Settlement is T+7. Contact your account manager before integration and onboard sellers before acceptance. Vaulting and subscriptions are unavailable (lines 19–34, 64–71).

`PAYER_ACTION_REQUIRED` means unpaid. PayPal captures automatically upon payment. The payer does not return to checkout. Rely on `PAYMENT.CAPTURE.COMPLETED` for success or `PAYMENT.CAPTURE.DECLINED` for failure. Vouchers default to five days and expiry requires a new order (lines 40–54).

Full, partial and multiple refunds within 365 days of capture require manual processing through an account manager and the payer’s name and bank details. Disputes and chargebacks are unsupported (lines 56–62).

## Related July 15, 2026 guide

The separate July `/oxxo` URL lists Mexico-only merchants, refunds as N/A, a three-day default and maximum voucher period, and `PAYMENT.CAPTURE.DENIED` for expiry or unsuccessful payment (July lines 13–15, 30–36, 679–680, 841–847). December `/oxxopay` lists AU, CA, MX and US sellers, manual refunds within 365 days of capture, a five-day default and `PAYMENT.CAPTURE.DECLINED` for failed capture, and warns against relying on a payer return despite July’s return and cancel URL instructions (December lines 25–31, 44–58, July lines 437–439).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/oxxopay-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/oxxo-2026-07-15|July 15, 2026 related guide, different URL]]
