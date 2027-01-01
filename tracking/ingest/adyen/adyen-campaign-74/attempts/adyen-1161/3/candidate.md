---
title: "Gift card iOS Drop-in integration"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/gift-cards/ios-drop-in"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/gift-cards/ios-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/gift-cards/ios-drop-in/2026-09-15.md"
tags: [adyen, gift-cards, ios, drop-in, partial-payments]
---

## Overview

The 2026-12-27 guide covers gift cards in an existing iOS Drop-in integration. Add each intended test variant in Customer Area. Gift cards require no additional request fields. Sessions is the default from Drop-in v5.0.0 onward (lines 25–40).

## Key takeaways

For Sessions partial payments, assign AdyenSession as partialPaymentDelegate at initialization. Your server sends the full purchase amount to /sessions. Drop-in handles subsequent requests (lines 39, 46–52, 161–179).

If both balance and transaction limit cover the purchase, Drop-in pays without creating an order. If either falls short, Drop-in creates a full-amount order and the shopper pays the remainder with another method. Once authorizations cover the total, ORDER_CLOSED with success true permits fulfillment before capture (lines 131–153).

If the shopper cancels the gift-card payment in Drop-in, Drop-in cancels the order. An unpaid remainder leads to expiry. Either produces ORDER_CLOSED with success false. Adyen schedules cancellation or refund without separate reversal webhooks per partial payment (lines 186–191).

For Advanced partial payments, implement balance checks and full-amount order creation on insufficient balance. When the shopper cancels the gift-card transaction, the merchant’s cancelOrder callback must request cancellation of the order through /orders/cancel (lines 40, 58–85).

Use the /payments resultCode for shopper messaging. After Authorised, merchants using manual capture must capture the payment (lines 87–98).

Simulation covers limited variants. Before live use, onboard with a provider, add the variant in live Customer Area and contact Support to add the gift card there (lines 33, 100–129).

> [!warning] Contradiction
> Conflict for Sessions partial payments. On 2026-09-15 the Sessions tab said iOS Drop-in required no gift-card-specific integration (lines 40–48). On 2026-12-27 it directs developers accepting partial payments to assign AdyenSession as partialPaymentDelegate at initialization. The merchant server makes only the full-amount /sessions request for that flow (lines 39, 46–52). The earlier blanket statement no longer describes Sessions partial payments.
>
> The summary of the 2026-09-15 capture incorrectly said the merchant could use another payment method for the remainder. Both captures identify the shopper as the person paying the remainder (2026-09-15 line 56 and 2026-12-27 lines 60, 149–151). The actor did not change.
>
> The 2026-12-27 guide newly documents the Sessions balance and transaction-limit branches and permits fulfillment on ORDER_CLOSED with success true once authorizations cover the full amount. If the shopper cancels the gift-card payment in Drop-in, Drop-in cancels the order. An unpaid remainder causes expiry. In either case Adyen sends ORDER_CLOSED with success false and schedules cancellation or refund without separate reversal webhooks per partial payment (lines 131–153, 186–191).
>
> Both captures retain the Sessions default from Drop-in v5.0.0, no additional gift-card request fields and the /payments partial-payment callbacks. In both, when the shopper cancels the gift-card transaction, cancelOrder must request cancellation of the order through /orders/cancel. December explicitly names /payments as Advanced (2026-09-15 lines 33–38, 50–81 and 2026-12-27 lines 35–40, 54–85). Both require capture after Authorised when manual capture is configured (2026-09-15 line 91 and 2026-12-27 line 95). Neither capture establishes when SDK behavior changed.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen page, last modified 2025-08-11 and captured 2026-09-15, describes gift-card additions to an existing iOS Drop-in integration. It distinguishes the default /sessions path from the /payments additional-use-case path, with a partial-payment delegate for the latter. See [[adyen]], [[adyen-online-payments]], and [[source-adyen-docs-payment-methods-gift-cards]] for provider onboarding and broader method context. Example code and simulated outcomes do not establish current eligibility or successful live processing.

### Key takeaways · 2026-09-15

- The page assumes an existing iOS Drop-in integration and intended test gift-card variants added in Customer Area. It says only a limited number of variants can be tested through a simulator; before live use, onboard with a provider and add the variant in live Customer Area (raw lines 23–31). It says no **additional gift-card request fields**; /sessions is the stated default from Drop-in v5.0.0 onward and /payments covers an additional use case (lines 33–38). This does not remove base endpoint fields.
- For the /sessions tab, the guide repeats the v5.0.0 default and says there is **no required gift-card-specific iOS Drop-in integration** (raw lines 40–48). That is a method-specific configuration statement, not a waiver of the existing Drop-in or account setup.
- For /payments, configure a gift-card partial-payment delegate: checkBalance calls /paymentMethods/balance, requestOrder calls /orders with the **total transaction amount** when gift-card balance is short, and cancelOrder calls /orders/cancel on cancellation (raw lines 50–62). The Swift example sketches these methods with placeholder balance/order completions and comments for the API calls; it is not an end-to-end request implementation (lines 64–81). The merchant can use another payment method for the remainder, but this page does not give its complete payment-order recipe; follow the partial-payments guide for that.
- The result section uses /payments response resultCode for the shopper message and separately says the outcome arrives asynchronously in a webhook. It lists Authorised, Cancelled, Error and Refused. Manual capture is an extra step **only when that capture mode is used** (raw lines 83–94). Do not equate a displayed response result with proof of final settlement.
- Provider-dependent test-card numbers and amount-last-three-digit outcome codes are **simulator cases**; test Customer Area Payment list is the status check (raw lines 96–117). For live use, the guide says to onboard with a gift-card provider, add its variant in live Customer Area, and contact Support to add the gift card there; only then does it mention small-amount tests using real gift-card details (lines 119–125). This page does not record a live test or grant operational authorization.

### Detail locators · 2026-09-15

- Existing iOS Drop-in, limited test variants and provider prerequisite: raw lines 23–31.
- No extra method fields and /sessions versus /payments route: raw lines 33–52.
- /payments partial-payment delegate methods and placeholder Swift sample: raw lines 54–81.
- Response, asynchronous webhook, result codes and conditional manual capture: raw lines 83–94.
- Provider-dependent simulator and live setup: raw lines 96–125.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-gift-cards]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/gift-cards/ios-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/gift-cards/ios-drop-in/2026-09-15|Gift card iOS Drop-in, captured 2026-09-15]]
