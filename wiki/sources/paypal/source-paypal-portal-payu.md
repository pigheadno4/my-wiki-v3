---
title: "PayPal developer portal · PayU"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payu"
raw_files:
  - "paypal-new/payu-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

PayU supports ecommerce bank redirects in CZK and PLN for payers in Czechia and Poland. Sellers in 33 countries must complete onboarding before accepting payments. Lines 25–40 list seller countries, T+3 settlement, full, partial and multiple refunds within 365 days of capture, and no disputes or vaulting.

The seller’s server creates a `CAPTURE` order through Orders v2. The JavaScript SDK option renders the checkout button and payment field. The payer selects a bank and approves each payment. PayPal captures automatically. Approval can occur after checkout closes. Fulfill on `PAYMENT.CAPTURE.COMPLETED`, never on the payer’s return alone. `PAYMENT.CAPTURE.DECLINED` signals capture failure (lines 44–59, 63–64).

## Integration detail

The create order response returns `PAYER_ACTION_REQUIRED` and a `payer-action` link while PayU approval is pending (line 52).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/payu-2026-12-26|December 26, 2026 website snapshot]]
