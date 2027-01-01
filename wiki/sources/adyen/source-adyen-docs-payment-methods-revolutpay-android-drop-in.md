---
title: "Adyen · Revolut Pay Android Drop-in"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/revolutpay/android-drop-in"
raw_files:
  - "adyen/docs/payment-methods/revolutpay/android-drop-in/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to add Revolut Pay to an existing Android Drop-in integration using Sessions or Advanced flow. It covers payment requests, redirect handling, recurring payments with stored details, browser-based testing and the separate request for live acceptance (lines 17–36, 102–138, 168–197, 223–233, 446–500 and 528–547).

## Key takeaways

Add Revolut Pay in your Customer Area before starting either flow. Sessions requires an existing Sessions Drop-in integration and Checkout API v68 or later. Advanced requires an existing Advanced Android Drop-in integration that handles `action.type` of `redirect`. The Advanced requirements give no API version minimum (lines 31–36 and 189–197).

For Sessions, the guide lists `shopperName`, `telephoneNumber`, `shopperEmail` and `shopperStatement` on `/sessions`. Advanced lists these fields on `/payments` and marks `paymentMethod.type` as required with value `revolutpay`. Neither table marks the four shopper fields as required. The Advanced response includes a redirect action. Both flows show how to hide the submit button by setting `setSubmitButtonVisible` to `false`. Its default is `true` (lines 40–49, 80–98, 201–219, 223–233 and 446–460).

The bank statement descriptor combines the Merchant name recorded in Merchant settings when Revolut Pay was added to the merchant account with the `shopperStatement` suffix. The base name cannot be changed afterward. The suffix allows up to 19 characters. Adyen recommends at most 22 characters for the complete descriptor because banks may truncate longer text. The tables list the allowed characters (lines 49 and 233).

Both recurring-payment sections specify `/payments` for token creation, including the section under Sessions. Include `storePaymentMethod` set to `true`, a unique `shopperReference` of 3–256 characters and the shopper’s RFC 5322-compliant `shopperEmail`. Ensure your server can receive recurring token lifecycle webhooks. Once the details are stored, `recurring.token.created` supplies the `storedPaymentMethodId` and `shopperReference`. Its `eventId` is the initial payment’s `pspReference` (lines 102–124 and 464–486).

For subsequent Revolut Pay payments, send the token in `paymentMethod.storedPaymentMethodId` on `/payments`, reuse the original `shopperReference`, set `shopperInteraction` to `ContAuth` and choose `Subscription` or `UnscheduledCardOnFile` for `recurringProcessingModel`. The token is also available through `/listRecurringDetails`. The v72 examples illustrate `Subscription` (lines 126–164 and 488–526).

For either flow, add Revolut Pay in the test Customer Area, create a payment request, follow the redirect and continue in the browser. The guide provides test sign-in and code instructions. After selecting Pay, choose Approve or Reject at the QR prompt. Both choices return you to `returnUrl`. Check the test payment in the test Customer Area under Payments > Payment list. Some interactions are simulated because the Revolut retail app has no test version. Before accepting live payments, submit a Revolut Pay request in the live Customer Area (lines 168–187 and 528–547).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 Sessions example. The same `/sessions` request gives `returnUrl` both an Android custom-scheme value and an HTTPS value. The example does not establish which value to use or how duplicate keys are handled (lines 51–76, especially 65 and 74).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/revolutpay/android-drop-in/2026-12-27|December 27, 2026 snapshot]]
