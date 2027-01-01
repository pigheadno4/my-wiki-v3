---
title: "PayPal developer portal · Integrate OxxoPay using the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/oxxopay/js-sdk"
raw_files:
  - "paypal-new/oxxopay/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Contact your account manager before integrating OxxoPay and onboard sellers before payment. Progressive onboarding is unsupported. JavaScript SDK v6 checks seller and payer eligibility before rendering hosted fields and the button. Use `testBuyerCountry` only in sandbox. The payer must be in Mexico. Create one purchase unit for MXN 1.00–10,000.00 on your server using Orders v2 (lines 25–32, 56–86).

Set `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for PayPal to capture when the payer pays cash at OXXO within five days. In `onApprove`, read the order and explain how to pay. The voucher is still unpaid. Manual capture returns `422`. Fulfill once only after server verification of `PAYMENT.CAPTURE.COMPLETED`, potentially days later. A declined capture requires a new order (lines 133–161, 205–250).

The webhook table includes `CHECKOUT.ORDER.DECLINED` alongside `CHECKOUT.PAYMENT-APPROVAL.REVERSED` for cancellation and refund after the capture window expires. The subscription list omits `CHECKOUT.ORDER.DECLINED` (lines 33, 251–252).

## Integration detail

OxxoPay uses three distinct identifiers. Load `oxxopay-payments` in the SDK, check eligibility with `oxxo_pay` and use `oxxo` as the Orders v2 payment source (lines 35–41).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/oxxopay/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
