---
title: "Adyen Google Pay Web Component express checkout"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/google-pay/web-component/express-checkout"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/google-pay/web-component/express-checkout/2026-12-27.md"
  - "adyen/docs/payment-methods/google-pay/web-component/express-checkout/2026-09-15.md"
tags: [adyen, google-pay, web-components, express-checkout]
---

## Overview

The 2026-12-27 guide covers Google Pay express checkout with Adyen Web Components using Advanced flow or, from Web v6.31.0, Sessions flow. Set up Google Pay first. Android remains unsupported. Sessions requires additional configuration to update the session amount (lines 23–38).

## Key takeaways

Configure shipping callbacks, default options and initial transaction information. Set isExpress to true, required from Web v6.0.0, or the payment data update callback will not fire. Check availability before mounting (lines 80–153, 295–308, 448–449).

Implement shipping and total recalculation in onPaymentDataChanged. Google Pay does not send changed totals to Adyen. Validate the amount before sending it. After shopper authorization, resolve or reject onAuthorized before Advanced onSubmit or Sessions beforeSubmit. Advanced passes the revised amount to onSubmit for /payments (lines 218–269).

Sessions amount updates require Checkout API v72 or later. Create the session with payable false. In beforeSubmit, have the server PATCH /sessions/{sessionId} with callback sessionData, the final amount calculated on the server and payable true. Never use the client amount. This enables submission and prevents further session updates. Pass returned sessionData to actions.resolve. The example rejects on error (lines 312–355).

Lines 359–383 cover wallet testing, test payment status and separate go-live steps.

> [!warning] Contradiction
> Conflict between the 2026-09-15 Advanced-only requirement (lines 25–28) and the 2026-12-27 addition of Sessions from Web v6.31.0 (lines 23–38). Android remains excluded. September explicitly listed Google setup and Customer Area enablement. December links to setup without establishing that enablement was removed. Both captures require merchant validation of changed totals and retain the Advanced onSubmit handoff to /payments (September lines 316, 356–358, December lines 218, 258–263). December adds a separate Sessions update before submission using Checkout API v72 or later, a server-calculated amount and a one-way change from payable false to true (lines 312–355). September showed shopper data logging before onSubmit (lines 360–373). December requires resolving or rejecting onAuthorized before the applicable submission callback (lines 267–289). The earlier summary overstated the need for the particular helper functions. Both guides require the merchant to supply the logic and give example names (September line 316, December line 218). December retains the v6.0.0 express flag requirement and explains the consequence of omission (September line 253, December lines 153, 448–449). December aligns the constructor, shipping option wrapper and mount variable across examples (September lines 51–73, 206, 229–233, 384–387, December lines 102, 127–131, 300–303, 410, 430–432, 524–527) and adds testing and go-live guidance (December lines 359–383).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 capture of Adyen's Google Pay express checkout Web Component guide (page metadata last modified 2025-11-06) describes a wallet checkout with shipping, total, and shopper-information callbacks. It applies only to an existing Web Components **Advanced flow** integration; the page explicitly excludes Android. The Google Pay setup steps and addition of the method in Adyen Customer Area precede the example. This is a historical integration guide, not evidence of current merchant eligibility or a successful payment. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- The example sets Google Pay `SHIPPING_ADDRESS` and `SHIPPING_OPTION` callback intents, asks for a shipping address and option, supplies initial options and `transactionInfo`, then checks `isAvailable()` before mounting. For Web v6.0.0 or later, it says `isExpress: true` is required. Sample US/USD prices, shipping countries, and options illustrate configuration; they do not establish universal market support.
- `onPaymentDataChanged` illustrates address validation and recalculation on initialization, address changes, or shipping-option changes. The merchant must implement the example's `fetchNewShippingOptions` and `calculateNewTransactionInfo` logic. A wallet-side changed amount is **not** sent to Adyen automatically: validate the updated amount and pass it to `onSubmit` for the server's `/payments` request. The guide does not show that request, a response, or an authorization/capture/settlement result.
- The `onAuthorized` callback in the example obtains Google Pay shopper information before `onSubmit`; its name is not proof of Adyen payment authorization. Optional `emailRequired`, `billingAddressRequired`, and `billingAddressParameters` request extra shopper fields.
- Read the snippets with care: the broad example uses `shippingOptions` while the step-by-step section uses `shippingOptionParameters`; the shipping example spells the constructor `GooglePlay` instead of `GooglePay`; and the mount snippet calls `googlepay.isAvailable()` but mounts `googlePay`. These are source-level mismatches, not validated runnable code.

### Detail locators · 2026-09-15

- Requirements, Advanced-only and Android exclusion: raw lines 21–28.
- Broad HTML/JavaScript sample, callback intents, initial shipping options and amount, data callbacks, shopper callback, and availability check: raw lines 30–174.
- Callback and shipping configurations: raw lines 186–247. v6 express flag and initial total: raw lines 249–284. Optional email and billing address: raw lines 286–312.
- Merchant-owned recalculation and amount-validation handoff to `onSubmit`/`/payments`: raw lines 314–358. Shopper-information callback and mount: raw lines 360–392.

### Related · 2026-09-15

- [[adyen-online-payments]] — parent online-payment integration concept.
- [[source-adyen-docs-payment-methods-google-pay-web-component]] — base Web Component integration; its Sessions/default path does not override this page's Advanced-only express scope.

## Raw Sources

- [[raw/adyen/docs/payment-methods/google-pay/web-component/express-checkout/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/google-pay/web-component/express-checkout/2026-09-15|Google Pay express checkout, captured 2026-09-15]]
