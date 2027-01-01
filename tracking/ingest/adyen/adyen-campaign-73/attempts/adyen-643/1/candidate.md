---
title: "Adyen Build Your Integration"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/build-your-integration"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/build-your-integration/2026-12-27.md"
  - "adyen/docs/online-payments/build-your-integration/2026-09-15.md"
tags: [adyen, online-payments, checkout-api, integration]
---

## Overview

Adyen recommends Sessions as the default for most online payments integrations. Before integrating a client-side library, choose between Sessions and Advanced according to technical requirements and the use cases you need to support (2026-12-27, lines 19–23).

## Key takeaways

With Sessions, the merchant server makes one Checkout API request to /sessions. Adyen sends payment data to the client application, and the merchant can optionally receive payment data on the server. With Advanced, the merchant server calls /paymentMethods, /payments and /payments/details, and Adyen sends payment data to that server (2026-12-27, lines 25–32).

Both flows support server confirmation of redirects and additional actions. The comparison assigns handling of both to the client for Sessions and to the client and server for Advanced (2026-12-27, lines 41–42 and 51–56).

Both flows support a separate page for shoppers to review their order or agree to terms before payment, exclusively with Web Drop-in or Web Components. Only Advanced is marked for changing payment method order for an individual transaction (2026-12-27, lines 46–47).

> [!warning] Contradiction
> Conflict. On 2026-09-15, only Advanced was marked for a separate page where shoppers agree to terms before payment (lines 44–45 and 54). On 2026-12-27, both Sessions and Advanced are marked for a separate order review or terms page before payment, limited to Web Drop-in or Web Components (lines 37–38 and 46). The earlier Advanced-only guidance for a terms page no longer applies to those Web integrations. On 2026-09-15, the guide separately described Sessions with additional methods, server responses from /payments and /payments/details, two or three server requests and shared client and server handling (lines 27, 37–39 and 58–63). On 2026-12-27, it compares two flows and says Sessions can optionally provide payment data on the server without specifying how (lines 25–32 and 51–56). This omission does not establish that additional methods were withdrawn. Sessions remains the recommended default. The one-request Sessions and three-request Advanced descriptions, their handling responsibilities and the Advanced-only marking for per-transaction payment method ordering remain unchanged (2026-09-15, lines 19, 27, 32, 53 and 58–63, compared with 2026-12-27, lines 19, 27, 32, 47 and 51–56).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen online-payments guide is a server-side flow selection map for integrations that pair Adyen client-side libraries with Checkout API requests. It recommends Sessions as the default for most online-payment integrations and contrasts it with Sessions plus additional methods and the Advanced flow. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- Choose the server-side implementation before integrating a client-side library, based on the technical requirements and use cases the integration must support.
- In the Sessions flow, the merchant server makes one `/sessions` request and Adyen sends payment data to the client-side application. The guide describes this as the recommended default for most integrations.
- In the Advanced flow, the merchant server makes `/paymentMethods`, `/payments`, and `/payments/details` requests, and Adyen sends payment data to the merchant server. The guide says this flow supports more use cases.
- Sessions with additional methods adds server requests to `/payments` and `/payments/details`, allowing responses on the merchant server. The comparison table counts two or three server endpoint requests for this variant.
- The captured comparison assigns redirect and additional-action handling only to the client for basic Sessions, but to both client and server for Sessions with additional methods and Advanced. In the supported-use-case table, changing payment-method order for one transaction and inserting a separate terms-agreement page are marked only for Advanced.
- This is a dated architecture-selection guide, not full implementation documentation or proof of current merchant eligibility, payment-method availability, successful payment execution, authorization, capture, or settlement. Its API Explorer links use `latest`, so the snapshot does not establish a fixed Checkout API version.
- This source is Adyen Docs website evidence. Its client-side-library link to GitHub is navigation only, not reviewed GitHub evidence.

### Detail locators · 2026-09-15

- Default recommendation and client/server framing: `Build your integration`, line 19.
- Flow-selection condition: `Choose your server-side implementation`, line 23.
- One-request Sessions data path: `Sessions flow: a single API request`, line 27.
- Three-request Advanced data path: `Advanced flow: three API requests`, line 32.
- Hybrid server-response path: `Sessions flow with additional methods`, line 39.
- Use-case and responsibility matrices: `Supported use cases`, lines 42–54, and `Integration comparison`, lines 56–63.
- `Get started`, lines 65–75: statement that Adyen offers web, mobile-device, and cross-platform solutions, followed by links to the Sessions and Advanced server-side flow pages.

### Related · 2026-09-15

- [[adyen]] — provider page.
- [[adyen-online-payments]] — provider-level online-payments architecture and lifecycle route.

## Raw Sources

- [[raw/adyen/docs/online-payments/build-your-integration/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/build-your-integration/2026-09-15|Adyen Build your integration (2026-09-15)]]
