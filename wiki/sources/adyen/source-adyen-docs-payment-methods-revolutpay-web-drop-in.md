---
title: "Adyen · Revolut Pay Web Drop-in"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/revolutpay/web-drop-in"
raw_files:
  - "adyen/docs/payment-methods/revolutpay/web-drop-in/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to add Revolut Pay to an existing Web Drop-in integration using Sessions or Advanced flow. It covers redirect handling, payment requests, recurring payments with shopper tokens, browser testing and the separate request for live acceptance.

## Key takeaways

Both flows require an existing Web Drop-in integration for the chosen flow, support for `action.type` set to `redirect`, and prior setup of Revolut Pay in your Customer Area. Sessions explicitly requires Checkout API v68 or later. The Advanced requirements table gives no API version minimum (lines 27–38 and 181–191). If you optionally import individual payment methods for tree shaking, include `redirect` in either flow (lines 82–90 and 195–203).

For Sessions, the `/sessions` additions table lists `shopperName`, `telephoneNumber`, `shopperEmail` and `shopperStatement` without marking them required. For Advanced, the `/payments` table also lists those fields and marks `paymentMethod.type` set to `revolutpay` as required. The Advanced response includes a redirect action (lines 42–51, 207–217 and 430–444).

The wiki found two conflicting `returnUrl` entries in the same Sessions example. Line 67 gives `adyencheckout://your.package.name` and line 76 gives `https://your-company.example.com/checkout?shopperOrder=12xy..`. The guide does not resolve which destination to use or which value takes precedence (lines 53–78).

The bank statement descriptor combines the merchant name recorded when Revolut Pay was added to the merchant account with the `shopperStatement` suffix. The base name cannot be changed afterward. The suffix allows up to 19 characters. Adyen recommends at most 22 characters for the complete descriptor because banks might truncate it (lines 51 and 217).

For recurring payments, both flow sections specify `/payments` for token creation. Include `storePaymentMethod` set to `true`, a unique `shopperReference` of 3–256 characters and the shopper’s RFC 5322 email address. Configure your server to receive recurring token lifecycle webhooks. Once the details are stored, `recurring.token.created` supplies the `storedPaymentMethodId`. Its `eventId` identifies the initial payment by `pspReference` (lines 94–116 and 448–470).

For subsequent `/payments` requests, put the token in `paymentMethod.storedPaymentMethodId`, reuse the original `shopperReference`, set `shopperInteraction` to `ContAuth` and use `Subscription` or `UnscheduledCardOnFile` for `recurringProcessingModel`. The token can also be retrieved through `/listRecurringDetails` (lines 118–132 and 472–486).

For either flow, add Revolut Pay in the test Customer Area, initiate a payment, follow the redirect and continue in the browser. The guide supplies test credentials and steps for approving or rejecting the payment. Both choices return you to `returnUrl`. Check the test Customer Area under Payments > Payment list for the payment status. Some interactions are simulated because the Revolut retail app has no test version. Submit a separate Revolut Pay request in the live Customer Area before accepting live payments (lines 160–179 and 514–533).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 Revolut Pay Web Drop-in guide. The same `/sessions` example assigns `returnUrl` an app URL on line 67 and an HTTPS URL on line 76. The guide leaves the choice and precedence unresolved (lines 53–78). Sessions requires Checkout API v68 or later. The Advanced requirements table gives no minimum, and the v71 payment and v72 recurring payment examples do not establish one (lines 35–38, 189–191, 224 and 491).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/revolutpay/web-drop-in/2026-12-27|December 27, 2026 snapshot]]
