---
title: "Adyen Titres-restaurant iOS Drop-in integration"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/titres-restaurant/ios-drop-in"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/titres-restaurant/ios-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/titres-restaurant/ios-drop-in/2026-09-15.md"
tags: [adyen, titres-restaurant, meal-voucher, ios, drop-in, partial-payments]
---

## Overview

Adyen’s 2026-12-27 Titres-restaurant guide requires iOS Drop-in 5.4.0 or later despite the general Sessions default from v5.0.0. Activate the method to obtain a Carte de domiciliation CONECS, then add it in Customer Area with your SIRET and Conecs MID. No additional method-specific request fields are required (lines 23–36).

## Key takeaways

For Sessions partial payments, the merchant server sends only POST /sessions for the full purchase amount. Set AdyenSession as partialPaymentDelegate when initializing Drop-in. Drop-in handles subsequent requests and returns the result in didComplete (lines 35–52, 136–158).

If voucher balance and transaction limit both cover the purchase, Drop-in pays without an order. Otherwise it creates a full-amount order and offers another method for the remainder. Once authorizations cover the total, ORDER_CLOSED with success true permits fulfillment before capture (lines 108–128).

Drop-in cancels the order if the shopper cancels the meal-voucher payment in Drop-in. An unpaid remainder causes expiry. Either way, Adyen schedules cancellation or refund of partial payments and sends ORDER_CLOSED with success false, without separate reversal webhooks per payment (lines 161–166).

Advanced partial payments require merchant callbacks for voucher balance checks, full-amount orders on insufficient balance and order cancellation when the shopper cancels the voucher transaction. Use the resultCode from the /payments response to show the shopper the payment result. Expect an asynchronous outcome webhook. Merchants using manual capture must capture Authorised payments (lines 36, 60–82, 89–98).

Obtain test credentials directly from Bimpli, Sodexo or Up Déjeuner. Contact Adyen Support for live activation before accepting live payments (lines 100–104).

> [!warning] Contradiction
> Conflict between the 2026-09-15 Sessions statement that no Titres-restaurant-specific iOS Drop-in integration was required (lines 40–48) and the 2026-12-27 requirement to assign AdyenSession as partialPaymentDelegate at initialization for partial payments (lines 42–52). The September summary’s unrestricted configuration statement no longer applies to that use case. December specifies one full-amount server request and explains how voucher balance and transaction limit determine whether Drop-in creates an order. It permits fulfillment on ORDER_CLOSED with success true once authorizations cover the total (lines 35, 108–128, 136–158). December distinguishes shopper cancellation of the meal-voucher payment in Drop-in, which causes Drop-in to cancel the order, from an unpaid remainder, which causes expiry. Both lead to ORDER_CLOSED with success false and scheduled cancellation or refund of partial payments without individual reversal webhooks (lines 161–166). September described /payments as an additional use case (lines 33–34, 50–62). December explicitly identifies it as Advanced and retains the balance check, full-amount order request on insufficient voucher balance and cancellation callback for shopper cancellation of the meal-voucher transaction (lines 35–36, 54–66). The 5.4.0 minimum, CONECS and Customer Area setup, Sessions didComplete result, use of the /payments resultCode to choose the shopper-facing response, mandatory capture after Authorised when manual capture is configured, issuer test credentials and separate live activation through Support remain unchanged (2026-09-15 lines 25–33, 48, 85–100 and 2026-12-27 lines 27–35, 52, 89–104).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This captured Adyen guide adds Titres-restaurant to an existing iOS Drop-in integration. It distinguishes the default `/sessions` path, which needs no method-specific iOS Drop-in configuration, from an additional-use-case `/payments` path with balance and order callbacks for split tender. It is documentation, not proof of current merchant or issuer eligibility, live activation, or a completed payment. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Setup and version qualification:** The requirements table sets a minimum iOS Drop-in version of **5.4.0**. Activate Titres-restaurant to obtain a *Carte de domiciliation CONECS*, then add the meal-voucher method in Customer Area with SIRET and Conecs MID. The API reference and Sessions tab also call `/sessions` the default from v5.0.0; that broader statement does not remove this page's 5.4.0 requirement. The page says no additional Titres-restaurant request fields are needed. [Raw: lines 21–44]
- **Sessions result:** For the `/sessions` tab, the page says no Titres-restaurant-specific iOS Drop-in integration is required. The payment result is returned in `didComplete`. This is distinct from the `/payments` callback configuration below. [Raw: lines 40–52]
- **Balance and order callbacks for `/payments`:** For the additional-use-case `/payments` path, configure `checkBalance` to call `/paymentMethods/balance` when the shopper pays with the meal voucher. When balance is below the transaction total, `requestOrder` calls `/orders` for the **total transaction amount** so the voucher and another method can fund a partial-payment order. If the shopper cancels the meal-voucher transaction, `cancelOrder` calls `/orders/cancel`. The Swift `PartialPaymentDelegate` block is an illustrative callback sketch, not evidence that an order or payment succeeded. [Raw: lines 50–81]
- **Outcome and capture boundary:** On the `/payments` path, use its `resultCode` to show the shopper a result and expect the outcome asynchronously by webhook. The listed outcomes are `Authorised`, `Cancelled`, `Error`, and `Refused`. If manual capture is used, an `Authorised` payment still needs capture. A low-balance order request or balance check is not itself payment authorization. [Raw: lines 83–94]
- **Test and live gate:** Test credentials must come directly from Bimpli, Sodexo, or Up Déjeuner. Live acceptance requires contacting Adyen Support to activate Titres-restaurant in the live environment. [Raw: lines 96–100]

### Detail locators · 2026-09-15

- iOS Drop-in purpose, CONECS/SIRET/MID setup, version and endpoint statements: pinned raw lines 15–44.
- Sessions `didComplete` result and `/payments` conditional callbacks with Swift sketch: pinned raw lines 46–81.
- `/payments` result codes, asynchronous webhook, manual capture, and test/live steps: pinned raw lines 83–106.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider online payment architecture and method routes.
- [[source-adyen-docs-payment-methods-titres-restaurant]] — separate meal-voucher method overview.

## Raw Sources

- [[raw/adyen/docs/payment-methods/titres-restaurant/ios-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/titres-restaurant/ios-drop-in/2026-09-15|Titres-restaurant iOS Drop-in, captured 2026-09-15]]
