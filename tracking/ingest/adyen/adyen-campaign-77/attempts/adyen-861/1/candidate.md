---
title: "Adyen · Apple Pay express checkout · React Native"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/apple-pay/react-native-component/express-checkout"
raw_files:
  - "adyen/docs/payment-methods/apple-pay/react-native-component/express-checkout/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to configure the Apple Pay Component for express checkout in a React Native app on iOS. Shoppers can select Apple Pay directly from a product or cart screen, provide billing and shipping information in the Apple Pay sheet and authorize payment there. Your app updates the sheet as selections change and validates the details before your server submits the payment (lines 19–21, 35–56 and 298–319).

## Key takeaways

Use an Advanced flow React Native Components integration v2.11.0 or later on iOS. First set up the Apple Pay Component and Apple Pay with your own certificate. Coupon codes require iOS 15 or later (lines 23–31).

Add summaryItems and shippingMethods to the applepay object in your AdyenCheckout configuration. Each shipping method requires a label and amount. An identifier is recommended to distinguish methods. The final summary item is the displayed total. Apple Pay uses decimal amounts and Adyen uses integer minor units. Make sure the amounts represent the same total when submitting payment (lines 84–109).

When the shopper selects or changes a shipping address, use onShippingContactChange. For an address you accept, offer the supported shipping methods and recalculate the total. For an address you cannot ship to, resolve with an error instead of new methods. The sheet stays open for correction. The Netherlands-only rule is an example (lines 143–190). When the shopper changes shipping method, include the selected method’s cost in the updated total through onShippingMethodChange (lines 192–218).

To offer coupons on iOS 15 or later, set supportsCouponCode to true. In onCouponCodeChange, return updated summary items with the discount for a valid code or an error for an invalid code. Use the shopper’s selected shipping method when recalculating. The example assumes standard shipping. Omitting summary items or shipping methods from a coupon or shipping contact update retains the corresponding current values (lines 106–109, 149–157 and 221–268).

Check AdyenApplePay.isAvailable with the applepay object from the /paymentMethods response and your AdyenCheckout configuration. Render ApplePayButton when available and call start('applepay') from onPress using useAdyenCheckout (lines 296–319 and 327–357).

After the shopper authorizes with Face ID or Touch ID, the Component invokes onAuthorize before submission. Check the billing contact, shipping contact and selected shipping method. Call actions.resolve() to continue or actions.reject(errors) to stop the payment and keep the sheet open for correction. Your server submits the payment to Adyen (lines 52–81 and 270–281). ApplePayError requires a type and a message translated into the shopper’s language. Specify a field to highlight it (lines 373–399).

Test with Apple’s test card numbers and check the test payment in the test Customer Area under Payments > Payment list. For live processing, your API credential needs the API Clientside Encryption Payments role. Set up Apple Pay on your Apple Pay Developer account for your live merchant identifier (lines 359–371).

> [!info] Scope and limitations
> The December 27 guide distinguishes shopper authorization in the Apple Pay sheet from server submission. Resolving onAuthorize lets the payment continue. It does not establish that Adyen received or approved the payment. Check test payment status in the test Customer Area (lines 52–81, 270–281 and 359–365).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/apple-pay/react-native-component/express-checkout/2026-12-27|December 27, 2026 snapshot]]
