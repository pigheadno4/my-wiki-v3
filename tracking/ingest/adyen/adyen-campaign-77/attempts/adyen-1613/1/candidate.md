---
title: "Adyen · Revolut Pay Android Component"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/revolutpay/android-component"
raw_files:
  - "adyen/docs/payment-methods/revolutpay/android-component/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to add Revolut Pay to an existing Android Components integration using Sessions or Advanced flow. It covers redirect handling, recurring payments with shopper tokens, browser-based testing and the request for live access (lines 17–38, 180–265, 267–275 and 606–707).

## Key takeaways

For both flows, add Revolut Pay in your Customer Area before starting and configure the existing Android Components integration to handle a redirect. Sessions requires Checkout API v68 or later and adds payment details to `/sessions`. Advanced requires `paymentMethod.type` set to `revolutpay` in `/payments` and returns a redirect action. The Advanced requirements table gives no Checkout API minimum (lines 31–51, 269–275, 383–393 and 606–620).

Both flows specify `InstantPaymentComponent`. The Sessions import examples show `redirect`, while Advanced shows `instant`. Both add `components-compose` when using Jetpack Compose. The submit button is visible by default and `setSubmitButtonVisible(false)` hides it (lines 82–129, 279–326). The Compose examples require a unique key for each different screen or payment session and a new value to reset the Component (lines 143–151 and 341–348).

For either flow, the statement descriptor starts with the merchant name recorded when Revolut Pay was added to the merchant account. That name cannot be changed afterward. The `shopperStatement` suffix allows up to 19 characters. Adyen recommends at most 22 characters for the complete descriptor because banks may truncate longer text (lines 51 and 393).

Both recurring sections instruct you to create a token through `/payments` with `storePaymentMethod` set to `true`, a unique `shopperReference` of 3–256 characters and a valid RFC 5322 `shopperEmail`. Configure your server to receive recurring token lifecycle webhooks. Once the details are stored, `recurring.token.created` supplies `storedPaymentMethodId`. Its `eventId` identifies the initial payment by `pspReference` (lines 189–204 and 631–646).

For subsequent `/payments` requests, put the token in `paymentMethod.storedPaymentMethodId`, reuse the original `shopperReference`, set `shopperInteraction` to `ContAuth` and select `Subscription` or `UnscheduledCardOnFile` for `recurringProcessingModel`. You can also retrieve the token through `/listRecurringDetails` (lines 206–218 and 648–660).

In the test Customer Area, add Revolut Pay, initiate a payment and follow the redirect in the browser. At the QR prompt, choose Approve or Reject. Both paths return to `returnUrl`. Check the test result under Payments > Payment list. Some interactions are simulated because the Revolut retail app has no test version. Before accepting live payments, submit a separate request for Revolut Pay in the live Customer Area (lines 246–265 and 688–707).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 Android examples. The Sessions examples look up `PaymentMethodTypes.SCHEME` for Revolut Pay, while the Advanced examples look up `"revolutpay"`. The Sessions request also gives two different `returnUrl` values. The guide does not resolve which Sessions lookup or return URL to use, so the examples alone cannot establish a working configuration (lines 67, 76, 127–139, 162–168, 324–336 and 360–370).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/revolutpay/android-component/2026-12-27|December 27, 2026 snapshot]]
