---
title: "Adyen · KCP Direct Card Capture Web Component"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/korean-cards-direct/web-component"
raw_files:
  - "adyen/docs/payment-methods/cards/korean-cards-direct/web-component/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s December 27, 2026 guide explains how to add KCP Direct Card Capture for Korean-issued cards to an existing Advanced flow Web Components integration. It covers shopper authentication, one-time payments, subscription token creation and reuse, and issuer-processed monthly installments (lines 17–40, 591–697, 730–741).

## Key takeaways

Add KCP Direct Card Capture in your Customer Area before starting. Only Advanced flow Web Components are supported. Drop-in and Sessions are excluded (lines 27–40, 734).

Import `Card` and set `configuration.koreanAuthenticationRequired` to `true` and `countryCode` to `KR` as shown in the configuration example. The guide illustrates `checkout.create('scheme', ...)` in the configuration and implementation notes and `new Card(checkout, ...)` in the initialization section (lines 44–82, 99–111, 734).

The Component requires the standard card fields and two additional shopper inputs before submission. For `additionalData["kcp.cardTaxno"]`, collect the cardholder’s six-digit birthdate in YYMMDD format for a private card or the ten-digit corporate registration number for a corporate card. For `additionalData["kcp.cardPwd"]`, collect the first two digits of the card PIN. Pass `state.data` to your server for `/payments` (lines 76–95, 115–122, 140–155).

The KCP requirements cover all Korean-issued cards, including domestic cards and Korean-issued co-branded Visa, Mastercard, JCB, Diners and UnionPay cards. Do not limit them to `korean_local_card`. Include both fields for every one-time payment. Sending only one causes a validation error. KCP authentication replaces 3D Secure in this integration, which offers no chargeback liability shift (lines 734–740).

For subscriptions, render the Korean authentication fields whenever the shopper is present for the initial purchase or save. In the initial `/payments` request include both KCP fields, `storePaymentMethod` set to `true`, `shopperInteraction` set to `Ecommerce` and `recurringProcessingModel` set to `Subscription`. The example response places the token in `additionalData["recurring.recurringDetailReference"]` (lines 591–655).

For subsequent recurring charges, omit both KCP fields. Use the returned `recurringDetailReference` as `paymentMethod.storedPaymentMethodId`, set `shopperInteraction` to `ContAuth` and retain `recurringProcessingModel` as `Subscription`. The examples use the same `shopperReference` for creation and reuse (lines 630–639, 652–685, 737).

The card issuer processes monthly installments for up to 12 months. Installment requests below KRW 50,000 are rejected even if `installments.value` is set. Build your own selector, collect the shopper’s choice and pass it as `installments.value` in `/payments` (lines 688–697, 718–726, 741).

> [!info] Scope and limitations
> The December 27 guide limits KCP Direct Card Capture to Advanced flow Web Components. It explicitly excludes 3D Secure and chargeback liability shift. The example `Authorised` response does not establish live account eligibility, capture or settlement (lines 33–40, 571–587, 734–740).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/korean-cards-direct/web-component/2026-12-27|December 27, 2026 snapshot]]
