---
title: "Gift card Web Component"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/gift-cards/web-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/gift-cards/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/gift-cards/web-component/2026-09-15.md"
tags: [adyen, gift-cards, web, components, partial-payments]
---

## Overview

The December 27, 2026 guide adds gift cards to an existing Adyen Web Components integration. Add each variant to test in Customer Area. No additional gift-card fields are required. For Sessions partial payments, the merchant server sends only a full-amount /sessions request (lines 28–50).

## Key takeaways

Both Sessions tabs specify v6.0.0 or later. If either the balance or transaction limit falls short, the Component creates a full-amount order and makes the first partial payment. Use onOrderUpdated and data.order.remainingAmount to offer other payment methods. The guide describes updated data.sessionData from v6.48.0 (lines 66–108, 146–166, 415–431).

With a merchant Pay button, set showPayButton to false and call balanceCheck(). If both amounts cover the purchase, call resolve() in onRequiringConfirmation after shopper confirmation or reject() without confirmation. Full coverage needs no order (lines 154–166, 239–245, 423).

Once authorizations cover a Sessions order, ORDER_CLOSED with success true permits fulfillment before capture. An unpaid remainder at expiry triggers scheduled cancellation or refund and success false, without separate reversal webhooks per payment (lines 433–466).

Advanced requires a balance check. When accepting partial payments, create a full-amount order before payment on a short balance, make partial payments outside the Component and request order cancellation if the shopper cancels the gift-card transaction (lines 247–268, 329–357). Provider-specific simulation and live onboarding remain separate (lines 380–409).

> [!warning] Contradiction
> Conflict. On 2026-09-15, standard Sessions specified v5.18.0 or later and merchant-button Sessions specified v5.21.0 or later. Both used onOrderCreated with orderStatus.remainingAmount for a short balance. With a merchant button, sufficient balance led to shopper confirmation and submit() (lines 56–78, 142–160). On 2026-12-27, both tabs specify v6.0.0 or later and require onOrderUpdated after a gift-card partial payment leaves a remainder. Read data.order.remainingAmount. The guide describes updated data.sessionData from v6.48.0 (lines 66–108, 146–166, 187–201). The merchant button still calls balanceCheck(), now with showPayButton set to false. If both the balance and transaction limit cover the purchase, call resolve() after shopper confirmation or reject() if the shopper does not confirm. Either shortfall triggers a partial payment. The example shows only confirmation, while the table also specifies rejection (2026-12-27 lines 154–184, 239–245, 415–429).
>
> Both captures describe /sessions as the general default from v5.0.0 and require no additional gift-card fields (2026-09-15 lines 35–40, 2026-12-27 lines 45–50). December adds a v6 import and explicitly calls isAvailable() in the standard Sessions mount example (2026-09-15 lines 128–140, 2026-12-27 lines 37–43, 131–144). The retained v5 construction examples do not establish v5 support for the revised Sessions callbacks or withdrawal of earlier support (2026-12-27 lines 68, 110–129, 148, 203–222).
>
> September described Sessions remainder handling without specifying the order closure sequence (2026-09-15 lines 62–105, 155–201, 400–412). December assigns subsequent Sessions requests to the Component and permits fulfillment before capture on ORDER_CLOSED with success true when authorizations cover the full order. An unpaid remainder at expiry produces success false and scheduled cancellation or refund without individual reversal webhooks (2026-12-27 lines 49, 411–466).
>
> The October 30 summary of the September capture could make Advanced order handling sound mandatory for every /payments integration. Both captures require a balance check. Only when accepting partial payments must the merchant configure order creation and cancellation. A short balance then triggers a full-amount order before any payment, the merchant makes partial payments outside the Component, and shopper cancellation of the gift-card transaction triggers an order cancellation request (2026-09-15 lines 244–265, 326–354, 2026-12-27 lines 49–50, 247–268, 329–357). Provider-specific testing and separate live onboarding remain unchanged (2026-09-15 lines 377–406, 2026-12-27 lines 380–409).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured Adyen guide adds gift-card payments to an existing Web Components integration. It separates Sessions, Sessions with a merchant-owned Pay button, and /payments paths, each with different balance and partial-order behavior. See [[adyen]], [[adyen-online-payments]], and [[source-adyen-docs-payment-methods-gift-cards]] for provider onboarding and broader gift-card scope. Sample outcomes do not prove current account enablement or real payment success.

### Key takeaways · 2026-09-15

- The guide assumes existing Web Components and says to add each gift-card variant intended for testing in Customer Area. It says no additional gift-card request fields; /sessions is the default for Components v5.0.0 or later, while /payments is offered for an additional use case (raw lines 28–40). Base endpoint fields still apply.
- **Sessions Component:** this tab says Components v5.18.0+. Configure onOrderCreated(orderStatus) for a gift card whose balance is below the transaction amount; orderStatus.remainingAmount gives the remainder, and the existing AdyenCheckout instance can create another method's Component for it (raw lines 56–70). iDEAL and card are examples (lines 72–105). Construction differs for v6.0.0+ (new Giftcard) versus v5.x.x or earlier (checkout.create); mount only after availability is checked (lines 107–140).
- **Sessions with own Pay button:** this tab says Components v5.21.0+. The button must call balanceCheck(); if balance covers the full amount, onRequiringConfirmation calls for shopper confirmation before submit() makes payment. A short balance invokes onOrderCreated for the remainder (raw lines 142–162). The sample uses window.giftcard without showing a global assignment and has incomplete object syntax; do not copy it as a full runnable recipe (lines 164–181). A later mount example explicitly calls isAvailable() (lines 224–242).
- **/payments Component:** this tab applies if /payments was implemented or Components were integrated before v5.18.0. Configure onBalanceCheck to call /paymentMethods/balance. If balance is short, no payment has yet been made: onOrderRequest creates a full-amount /orders order and onOrderCancel calls /orders/cancel; subsequent partial /payments calls take place outside the Component using pspReference, orderData and remainingAmount (raw lines 244–265, 326–354). The onOrderRequest table label has stray []() markup, and the JS event example omits separators; use the prose and endpoint route rather than treating the snippet as copy-ready (lines 260–287).
- Test card numbers and amount-last-three-digit outcomes are provider-dependent simulator examples, not production guarantees (raw lines 377–398). Before live payments, the page says to onboard with a provider, add its variant in live Customer Area and contact Support to add the gift card there; it suggests real-detail, small-amount end-to-end live tests afterward (lines 400–406). This snapshot does not establish a current provider agreement or authorize live operations.

> [!warning] Version and example scope
> Keep Sessions onOrderCreated remainder handling separate from the explicit /payments balance/order/partial-payment path. The own-button and /payments JavaScript snippets are incomplete, and the first Sessions mount snippet calls .then() on the Component while later snippets show isAvailable() (raw lines 128–140, 164–181, 224–242, 267–287, 311–324). Verify the SDK version and base integration before using a sample.

### Detail locators · 2026-09-15

- Requirements and API-reference scope: raw lines 28–40.
- Sessions v5.18+ partial-order callback, versioned construction and mount: raw lines 56–140.
- Own-button v5.21+ balance check and confirmation: raw lines 142–242.
- /payments balance/order/cancel callbacks and external partial payments: raw lines 244–354.
- Optional custom logo: raw lines 356–375.
- Provider-dependent simulator and live onboarding steps: raw lines 377–406.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-gift-cards]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/gift-cards/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/gift-cards/web-component/2026-09-15|Gift card Web Component, captured 2026-09-15]]
