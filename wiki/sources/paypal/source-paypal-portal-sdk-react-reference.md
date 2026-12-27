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

The portal specifies `useEligibleMethods` for `PayLaterOneTimePaymentButton`, `PayPalCreditOneTimePaymentButton` and `PayPalCreditSavePaymentButton`. The [[source-github-paypal-js|React v11 README at 9ff5746]] also allows server-prefetched eligibility through the provider’s `eligibleMethodsResponse` prop (lines 503–507, 664–668 and 713–717). Custom button examples obtain eligibility details through `usePayPal` (lines 564–640, 700–736, 868, 902, 1065). Venmo one-time payments are US only (line 844). Servers can prefetch eligibility for the provider (lines 1733–1802).

The portal describes a pre-created `orderId` as an alternative to `createOrder` for all one-time buttons. The React v11 README excludes `ApplePayOneTimePaymentButton`, which requires `createOrder` during authorization (lines 906–927). Save buttons accept a vault setup token, and subscription creation returns a subscription ID. Session completion can mean approval, cancellation or error. The card example calls capture separately after successful submission (lines 1112–1124, 1533–1546, 1994–2009, 2307–2329).

**Warning.** The subscription note allows only `auto`, `popup`, `modal` and experimental `payment-handler`, which requires a modern browser. The props table also lists `redirect`, leaving subscription redirect support unresolved. It warns against desktop `modal` because cookie limits can affect authentication (lines 1101–1102, 1153–1170).

Both portal captures exclude `presentationMode` for `PayPalGuestPaymentButton`. The December 17 React v11 README lists the prop (lines 549–553). The separate [[source-paypal-portal-sdk-js-reference|JavaScript guest session]] lists only `auto` for `start()`, leaving React prop support unresolved. The React README also treats `components` as optional with the stated default.

## Changes since July 15, 2026

The provider component list adds `paypal-messages`, `applepay-payments` and `googlepay-payments` (July lines 51–61, December lines 56–68). Several Props sections replace commented placeholders with blank space (July lines 802–806 and 1443–1463, December lines 809–813 and 1450–1470), while the subscription redirect conflict remains (July lines 1094–1095 and 1158–1159, December lines 1101–1102 and 1165–1166).

## Related

- Company [[paypal]]
- Topic [[paypal-web-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/react/reference-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/react/reference-2026-07-15|July 15, 2026 comparison snapshot]]
