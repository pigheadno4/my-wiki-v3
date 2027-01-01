---
title: "Adyen · Revolut Pay Web Component"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/revolutpay/web-component"
raw_files:
  - "adyen/docs/payment-methods/revolutpay/web-component/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to add Revolut Pay to an existing Web Components integration using Sessions or Advanced flow. It covers redirect handling, payment requests, recurring payments with shopper tokens, browser testing and the separate request for live acceptance (lines 17–38, 116–152, 180–209, 241–251 and 482–565).

## Key takeaways

Both flows require an existing Web Components integration for the selected flow, support for `action.type` set to `redirect` and prior addition of Revolut Pay in your Customer Area. Sessions requires Checkout API v68 or later. The Advanced requirements table gives no API minimum (lines 27–38 and 201–209).

For Sessions, the guide lists `shopperName`, `telephoneNumber`, `shopperEmail` and `shopperStatement` for `/sessions` without marking them required. It says no additional Revolut Pay configuration parameters are needed (lines 42–51 and 94–96). For Advanced, `/payments` requires `paymentMethod.type` set to `revolutpay` and lists the same four additional fields without required marks. The response includes a redirect action. The example shows `RedirectShopper` (lines 241–251 and 464–478).

For both flows, the bank statement descriptor starts with the Merchant name recorded in Merchant settings when you add Revolut Pay to the merchant account. The guide says this name cannot be changed afterward. The `shopperStatement` suffix allows up to 19 characters. Adyen recommends at most 22 characters for the complete descriptor because banks may truncate longer text. The allowed characters appear in lines 51 and 251.

Both recurring sections direct you to create a token through `/payments` with `storePaymentMethod` set to `true`, a unique `shopperReference` of 3–256 characters and an RFC 5322-compliant `shopperEmail`. Ensure your server can receive recurring token lifecycle webhooks. Once payment details are stored, `recurring.token.created` supplies the shopper reference and `storedPaymentMethodId`. Its `eventId` identifies the initial payment by `pspReference` (lines 123–138 and 489–504).

For subsequent `/payments` requests, send the token in `paymentMethod.storedPaymentMethodId`, reuse the original `shopperReference`, set `shopperInteraction` to `ContAuth` and use `Subscription` or `UnscheduledCardOnFile` for `recurringProcessingModel`. The guide also identifies `/listRecurringDetails` as a way to retrieve the token. The v72 requests illustrate subscriptions (lines 140–178 and 506–544).

For either flow, add Revolut Pay in the test Customer Area, create a payment request, follow the redirect and continue in the browser. The guide supplies test credentials and instructions for approving or rejecting the payment in the modal. Both choices return you to `returnUrl`. Check the test Customer Area under Payments > Payment list for status. Some interactions are simulated because there is no test Revolut retail app. Before accepting live payments, submit a separate Revolut Pay request in the live Customer Area (lines 180–199 and 546–565).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 Web Component examples. Both flows import `Redirect` but instantiate `new redirect(checkout, ...)` with different capitalization (lines 89, 107, 220 and 232). The Sessions example also supplies two different `returnUrl` values in one request (lines 67 and 76). The capture does not establish that these examples work as written or which return URL would take effect.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/revolutpay/web-component/2026-12-27|December 27, 2026 snapshot]]
