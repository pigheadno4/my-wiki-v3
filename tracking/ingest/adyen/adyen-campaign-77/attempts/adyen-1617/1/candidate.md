---
title: "Adyen · Revolut Pay iOS Component"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/revolutpay/ios-component"
raw_files:
  - "adyen/docs/payment-methods/revolutpay/ios-component/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to add Revolut Pay to an existing iOS Components integration using Sessions or Advanced flow. It covers redirect handling, payment requests, recurring payments with shopper tokens, browser-based testing and the request for live access.

## Key takeaways

Both flows require an existing iOS Components integration for the chosen flow, redirect handling and prior addition of Revolut Pay in the Customer Area. Sessions explicitly requires Checkout API v68 or later. The Advanced requirements give no API minimum (lines 27–38, 195–205).

Neither flow needs additional Revolut Pay configuration parameters. The Swift examples check for `revolutpay` before showing the Component, initialize `InstantPaymentComponent` and call `initiatePayment()`. Sessions assigns `session` as the delegate. Advanced assigns `self` (lines 82–106, 209–232).

Sessions lists additional fields for `/sessions`. Advanced requires `paymentMethod.type` set to `revolutpay` in `/payments` and returns a redirect action. Both tables list `shopperName`, `telephoneNumber`, `shopperEmail` and `shopperStatement` without required marks. The statement descriptor uses the merchant name fixed when Revolut Pay was added, followed by a `shopperStatement` suffix of up to 19 characters. Adyen recommends at most 22 characters overall because banks may truncate longer descriptors (lines 42–51, 236–246, 459–473).

Both recurring sections specify `/payments` for token creation. Include `storePaymentMethod` set to `true`, a unique `shopperReference` of 3–256 characters and the shopper’s RFC-5322 email address. Configure your server to receive recurring token lifecycle webhooks. Once details are stored, `recurring.token.created` supplies `storedPaymentMethodId`. Its `eventId` identifies the initial payment by `pspReference` (lines 117–132, 484–499).

For subsequent `/payments` requests, use `paymentMethod.storedPaymentMethodId` from that webhook or `/listRecurringDetails`, the same `shopperReference`, `shopperInteraction` set to `ContAuth` and `recurringProcessingModel` set to `Subscription` or `UnscheduledCardOnFile` (lines 134–148, 501–515).

In the test Customer Area, add Revolut Pay, then create a payment request, follow the redirect and continue in the browser. The guide supplies test credentials and instructions for approving or rejecting the payment. Both choices return you to `returnUrl`. Check the test Customer Area under Payments > Payment list for status. Some interactions are simulated because the Revolut retail app has no test version. Before accepting live payments, submit a Revolut Pay request in the live Customer Area (lines 174–193, 541–560).

> [!info] Scope and limitations
> The December 27 Sessions example contains two different `returnUrl` values, an app URL and an HTTPS URL. The wiki flags this as an ambiguity in the example. The guide requires redirect handling but does not establish which duplicate value takes precedence (lines 37, 53–78).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/revolutpay/ios-component/2026-12-27|December 27, 2026 snapshot]]
