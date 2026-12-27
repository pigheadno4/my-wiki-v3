---
title: "PayPal developer portal · React SDK v6 reference"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/react/reference"
raw_files:
  - "paypal-new/sdk/react/reference-2026-12-26.md"
  - "paypal-new/sdk/react/reference-2026-07-15.md"
tags: [paypal, web-sdk]
---

## Overview

React SDK v6 developers initialize checkout through `PayPalProvider` with either `clientId` or `clientToken`, never both. The props table marks `environment` and `components` required but lists a `paypal-payments` default (lines 24–77).

`PayLaterOneTimePaymentButton`, `PayPalCreditOneTimePaymentButton` and `PayPalCreditSavePaymentButton` require `useEligibleMethods`. Custom button examples obtain eligibility details through `usePayPal` (lines 564–640, 700–736, 868, 902, 1065). Venmo one-time payments are US only (line 844). Servers can prefetch eligibility for the provider (lines 1733–1802).

One-time buttons accept an order ID, save buttons a vault setup token, and subscription creation returns a subscription ID. Session completion can mean approval, cancellation or error. The card example calls capture separately after successful submission (lines 1112–1124, 1533–1546, 1994–2009, 2307–2329).

**Warning.** The subscription note allows only `auto`, `popup`, `modal` and experimental `payment-handler`, which requires a modern browser. The props table also lists `redirect`, leaving subscription redirect support unresolved. It warns against desktop `modal` because cookie limits can affect authentication (lines 1101–1102, 1153–1170).

## Changes since July 15, 2026

The provider component list adds `paypal-messages`, `applepay-payments` and `googlepay-payments` (July lines 51–61, December lines 56–68). Several Props sections replace commented placeholders with blank space (July lines 802–806 and 1443–1463, December lines 809–813 and 1450–1470), while the subscription redirect conflict remains (July lines 1094–1095 and 1158–1159, December lines 1101–1102 and 1165–1166).

## Related

- Company [[paypal]]
- Topic [[paypal-web-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/react/reference-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/react/reference-2026-07-15|July 15, 2026 comparison snapshot]]
