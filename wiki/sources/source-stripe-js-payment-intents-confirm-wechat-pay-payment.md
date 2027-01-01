---
title: "Stripe — Confirm a WeChat Pay payment"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-payment-intents]
canonical_url: "https://docs.stripe.com/js/payment_intents/confirm_wechat_pay_payment"
raw_files:
  - "stripe-js-payment-intents-confirm-wechat-pay-payment-2026-12-29.md"
  - "stripe-js-payment-intents-confirm-wechat-pay-payment-2026-11-07.md"
---

## December 29, 2026 · Confirm a WeChat Pay payment

For a `PaymentMethod` already attached to the `PaymentIntent`, the December 29, 2026 Stripe.js reference directs web integrations to pass its ID as `data.payment_method` and set `data.payment_method_options.wechat_pay.client` to `web`. Call `stripe.confirmWechatPayPayment` with the Intent’s client secret when the customer submits the payment form.

Confirmation needs an attached `PaymentMethod`. Stripe.js can create and attach one from billing details or use an existing method ID (lines 9–12, 20–34 and 41–61).

Stripe.js handles the next action for customer authorization. Set `options.handleActions` to `false` to display the QR code yourself. QR display can take several seconds. Stripe recommends preventing resubmission and showing a waiting indicator during that time. On error, show the customer the error, re-enable the form and hide the indicator (lines 9–10, 16–18 and 36–39).

November 7, 2026 allowed callers to omit additional data when a `PaymentMethod` was already attached (lines 7–13). December 29, 2026 replaces that exception with instructions to send the attached method’s ID and adds the WeChat Pay client field with the value `web` (lines 7–13 and 23–34). Both signatures still mark `data` and `options` as optional. The edit changes the documented call for an attached method without establishing a runtime enforcement date or an error for omitted fields.

Evidence — [[raw/stripe-js-payment-intents-confirm-wechat-pay-payment-2026-12-29|Confirm a WeChat Pay payment, December 29]] · December 29, 2026, lines 7–18 for confirmation and waiting behavior, 20–39 for the client secret, request data and QR handling, and 41–75 for new, existing and attached PaymentMethods.

## Related

[[stripe]] · [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-js-payment-intents-confirm-wechat-pay-payment-2026-12-29|December 29, 2026 · Confirm a WeChat Pay payment]]

- [[raw/stripe-js-payment-intents-confirm-wechat-pay-payment-2026-11-07|Previous November 7 capture for comparison]]

