---
title: "Stripe Terminal: Additional Payment Methods (QR Code)"
type: source
date_ingested: 2026-04-24
date_updated: 2026-12-02
original_format: webpage
raw_files:
  - "stripe-changelog-dahlia-2026-04-22-klarna-payments-with-terminal-readers-qr-code-support-2026-11-07.md"
  - "stripe-changelog-basil-2025-05-28-terminal-wechat-pay-and-affirm-2026-11-07.md"
  - "stripe-terminal-additional-payment-methods-2025.md"
tags: [stripe, terminal, in-person, wechat-pay, affirm, paynow, qr-code, payment-methods, capture]
---

## Stripe Terminal: Additional Payment Methods (QR Code)

Guide for accepting WeChat Pay, Affirm, and PayNow via QR code on Terminal smart readers.

## Key Takeaways

### Supported methods and readers

- **Methods**: WeChat Pay (not in Japan), Affirm, PayNow
- **Readers**: Smart readers + Tap to Pay on Android — QR displayed on reader screen
- **Tap to Pay on iPhone**: app must handle QR display itself
- **Simulated reader NOT supported** — physical reader required for QR payment testing
- **No offline support** — active network required for all QR transactions

- [[source-stripe-api-charges-object#August 2025 Basil Terminal PayNow Charge details]] — 2025-08-27.basil reference. Dated Terminal-specific PayNow Charge details and reader surface.

### Capture support

| Method | Manual capture |
| --- | --- |
| `card_present` | ✓ |
| `affirm` | ✓ |
| `wechat_pay` | ✗ (automatic only) |
| `paynow` | ✗ (automatic only) |

**Hybrid pattern** (broadest compatibility): `capture_method: automatic` + `payment_method_options.card_present.capture_method: manual`

### QR payment flow

1. Create PI with non-card method types in `payment_method_types`
2. Process PI → reader shows QR code
3. Customer scans QR → completes payment on their device
4. Reader updates (usually within seconds); PI moves to final state
5. Listen to `payment_intent.succeeded`/`payment_intent.payment_failed` webhooks

**QR payments are asynchronous** — PI stays in `requires_action` after customer scans. Stripe sends `terminal.reader.action_succeeded` webhook when payment completes.

#### May 2025 Terminal WeChat Pay and Affirm preview

The `2025-05-28.preview` release describes in-person WeChat Pay and Affirm payments on Terminal smart readers and support for setting a return URL in non-card server-driven flows. Its REST table adds `location` and `reader` under both `payment_method_details.affirm` and `payment_method_details.wechat_pay` on Charge, PaymentAttemptRecord, and PaymentRecord. Those are returned payment-detail fields. (May raw lines 7–21.)

The REST table adds `confirm_config` to Reader Confirm PaymentIntent and `action.confirm_payment_intent` on the returned Reader. It separately adds `return_url` to Reader Process PaymentIntent `process_config` and to `action.process_payment_intent.process_config` on the Reader. See [[source-stripe-api-terminal-readers-object#Reader action and Location|Terminal Reader actions and Location]]. The preview note describes the available setting and leaves method-specific requirement, redirect outcome, and account access unspecified. The upgrade header was `Stripe-Version: 2025-05-28.preview`. (May raw lines 22–23 and 77–86.)

#### April 2026 Dahlia Terminal Klarna QR support

The April 22, 2026 Dahlia changelog documents in-person Klarna QR payments on Terminal smart readers capable of QR display. When Terminal requires customer interaction for Klarna, the PaymentIntent returns `next_action.klarna_display_qr_code` with QR data, PNG and SVG image URLs, and an expiration timestamp. The customer scans the code and completes the flow in the Klarna mobile app. If QR generation is unavailable, the flow falls back to the standard redirect URL method.

The REST table adds returned `location` and `reader` under `payment_method_details.klarna` on Charge, PaymentAttemptRecord, and PaymentRecord for reader-originated payments. The direct REST upgrade uses `Stripe-Version: 2026-04-22.dahlia`. The changelog leaves reader models, markets, account entitlement, expiry duration, and capture rules unspecified. See [[source-stripe-klarna#Key takeaways|Klarna]] for its separate product and private-preview scope and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### Affirm: `return_url` required

Affirm needs a `return_url` to redirect after authentication/cancellation. If not provided, customer sees Stripe's generic landing page.

### Free reader while QR pending

If QR takes too long (customer switched to app): call `cancel_action` to reset the reader. PI stays in `requires_action`; customer can still complete; reconcile via `payment_intent.succeeded`/`payment_intent.payment_failed` webhooks.

### US restriction

When deploying readers with **only** non-card payment methods in the US: **cart display not supported** at this time.

### Testing

Scan QR code with mobile phone in sandbox → URL goes to Stripe-hosted test payment page (or Affirm sandbox if enrolled; use SSN last 4: `0000` or `5678` for Affirm testing).

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

## Raw Sources

- [[raw/stripe-changelog-dahlia-2026-04-22-klarna-payments-with-terminal-readers-qr-code-support-2026-11-07|April 2026 Dahlia Terminal Klarna QR support changelog]]
- [[raw/stripe-changelog-basil-2025-05-28-terminal-wechat-pay-and-affirm-2026-11-07|May 28, 2025 Terminal WeChat Pay and Affirm preview changelog]]
- [[stripe-terminal-additional-payment-methods-2025]] — verbatim additional payment methods guide (921 lines; all 5 platforms)

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-terminal-payments-additional-payment-methods-2026-11-07|terminal/payments/additional-payment-methods · 2026-11-07]] — Additional QR code payment methods on Terminal readers for Server-driven, JavaScript, iOS, Android and React Native integrations
  - Server-driven `?terminal-sdk-platform=server-driven` (uncollected)
  - JavaScript `?terminal-sdk-platform=js` (uncollected)
  - iOS `?terminal-sdk-platform=ios` (uncollected)
  - Android `?terminal-sdk-platform=android` (uncollected)
  - React Native `?terminal-sdk-platform=react-native` (uncollected)
