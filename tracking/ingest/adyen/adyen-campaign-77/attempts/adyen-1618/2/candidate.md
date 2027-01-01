---
title: "Adyen · Revolut Pay iOS Drop-in"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/revolutpay/ios-drop-in"
raw_files:
  - "adyen/docs/payment-methods/revolutpay/ios-drop-in/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to add Revolut Pay to an existing iOS Drop-in integration using Sessions or Advanced flow. It covers payment requests, redirects, recurring payments with shopper tokens, browser-based testing and the request needed before accepting live payments.

## Key takeaways

Both flows require adding Revolut Pay in your Customer Area. Neither requires extra Revolut Pay configuration parameters in Drop-in. Sessions requires Checkout API v68 or later and lists additional fields for `/sessions`. Advanced requires redirect handling and marks `paymentMethod.type` set to `revolutpay` as required in `/payments`. The response includes a redirect action (lines 27–49, 80–82, 173–203, 416–430).

The wiki found two different `returnUrl` values in the same Sessions example. Line 65 gives `adyencheckout://your.package.name` and line 74 gives `https://your-company.example.com/checkout?shopperOrder=12xy..`. The guide does not resolve which destination to use or which value takes precedence (lines 51–76).

Both request tables list the funding person’s name and email, the shopper’s telephone number and `shopperStatement` without marking them required. The statement descriptor starts with the merchant name fixed when Revolut Pay was added to the merchant account. The `shopperStatement` suffix can contain up to 19 characters. Adyen recommends at most 22 characters for the complete descriptor because banks might truncate it (lines 44–49, 197–203).

Both recurring sections specify `/payments` for token creation. Include `storePaymentMethod` set to `true`, a unique `shopperReference` of 3–256 characters and the shopper’s RFC-5322 email address. Set up your server to receive recurring token lifecycle events. Once the details are stored, `recurring.token.created` supplies the `storedPaymentMethodId`. Its `eventId` identifies the initial payment by `pspReference` (lines 86–108, 434–456).

For subsequent `/payments` requests, put the token in `paymentMethod.storedPaymentMethodId`, reuse the original `shopperReference`, set `shopperInteraction` to `ContAuth` and choose `Subscription` or `UnscheduledCardOnFile` for `recurringProcessingModel`. The token is also available through `/listRecurringDetails` (lines 110–124, 458–472).

For either flow, add Revolut Pay in the test Customer Area, initiate the payment, follow the redirect and continue in the browser. The guide gives test credentials and steps to approve or reject at the QR prompt. Check the result under Payments > Payment list in the test Customer Area. Submit a separate request for Revolut Pay in the live Customer Area before accepting live payments (lines 152–171, 500–519).

> [!warning] Contradiction
> Conflict identified by the wiki in the Revolut Pay iOS Drop-in `/sessions` example. The same request gives an app URL and an HTTPS URL for `returnUrl`, leaving the intended destination and precedence unresolved (lines 65, 74). In both flows, approval and rejection in the browser test lead back to `returnUrl`. The return alone cannot establish payment success. Some interactions are simulated because there is no test Revolut retail app (lines 164–169, 512–517).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/revolutpay/ios-drop-in/2026-12-27|December 27, 2026 snapshot]]
