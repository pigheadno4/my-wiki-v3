---
title: "Adyen · Apple Pay express checkout · Flutter"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/apple-pay/flutter-component/express-checkout"
raw_files:
  - "adyen/docs/payment-methods/apple-pay/flutter-component/express-checkout/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s Flutter guide explains how to offer Apple Pay express checkout on iOS using Advanced flow. Shoppers can open the Apple Pay sheet directly from a product or cart screen, provide billing and shipping information, and authorize payment there. Your app updates the sheet as selections change and validates shopper details before your server submits the payment (lines 19–35, 48–56 and 343–345).

## Key takeaways

Use Flutter Components v1.11.0 or later with Advanced flow on iOS. First set up the Apple Pay Component and Apple Pay with your own certificate. Coupon codes require iOS 15 or later (lines 23–31).

Configure `ApplePayConfiguration` with `applePaySummaryItems` and `shippingMethods`. The last summary item is the displayed total and must match the amount submitted to Adyen. Specify the shipping contact fields you need and enable address editing if shoppers should be able to change their address (lines 83–109).

When a shopper selects or changes a shipping address, use `onSelectShippingContact` to offer supported shipping methods and recalculate the total for an accepted address. For an address you cannot ship to, return an error instead of new methods. Return `currentSummaryItems` to leave the payment unchanged. The sheet stays open for correction. The Netherlands restriction is an example (lines 148–196). When the shopper changes shipping methods, `onSelectShippingMethod` must return summary items including the selected cost. It cannot return errors (lines 198–210).

On iOS 15 or later, set `supportsCouponCode` to true to show the coupon field. Use `onChangeCouponCode` to return discounted summary items and any applicable shipping methods. For an invalid code, return an error instead of a discount so the shopper can correct it (lines 106–107 and 241–257).

After the shopper authorizes with Face ID or Touch ID, the Component calls `onAuthorize` for your checks. Success allows payment processing to continue. Failure stops the payment and leaves the sheet open for correction. Use `ApplePayPaymentError` with a type and translated description, optionally identifying the field to highlight (lines 52–56, 305–316 and 397–423).

Get Apple Pay from the `/paymentMethods` response and add `AdyenApplePayComponent` where you offer express checkout. Set `amount` on `ApplePayComponentConfiguration`, provide `AdvancedCheckout` with `onSubmit`, and show the shopper the `PaymentResult` received through `onPaymentResult`. Your server submits the payment to Adyen. The Component checks device availability and supports `onUnavailable` and `unavailableWidget` for the unavailable case (lines 75–80 and 343–365).

Test with Apple’s test cards and check the test payment in the test Customer Area under Payments > Payment list. Live processing requires the API Clientside Encryption Payments role on your API credential and Apple Pay setup on your Apple Pay Developer account for your live merchant identifier (lines 383–395). The combined Dart example uses the test environment (lines 425–606).

> [!info] Scope and limitations
> For Flutter Advanced flow on iOS, `onAuthorize` success permits submission but does not establish payment success. Your server still submits the payment to Adyen, and `onPaymentResult` supplies the outcome when processing finishes (lines 52–56, 75–80, 305–316 and 355–358).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/apple-pay/flutter-component/express-checkout/2026-12-27|December 27, 2026 snapshot]]
