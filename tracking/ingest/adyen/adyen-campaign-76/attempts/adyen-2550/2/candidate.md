---
title: "Adyen Standard integration with Web Drop-in"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/standard/integration/drop-in"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/standard/integration/drop-in/2026-12-27.md"
  - "adyen/docs/standard/integration/drop-in/2026-09-15.md"
tags: [adyen, online-payments, standard-integration, web-drop-in, sessions, webhooks]
---

## Overview

The December 27, 2026 Standard Web Drop-in Sessions guide requires a merchant payment server, checkout website and webhook server. Use Checkout API v72 or later, a server library released on or after March 30, 2026 and Web Drop-in v6.30.0 or later. For WCAG 2.2 conformance, use v6.40.2 or later (lines 44–70).

## Key takeaways

Prepare the Customer Area roles, credentials, default payment roles and standard webhook subscription. WebViews are unsupported during checkout. If an iframe hosts a redirect flow, it must share the parent window’s domain. With SSR, initialize checkout on the client. Strict CSP can block native 3DS2 challenges (lines 29–42).

The server posts to /sessions and passes id and sessionData to the website. Distinguish the payment reference from the case-sensitive shopperReference. Exclude personal information from shopperReference and returnUrl. Tokenization requires additional parameters (lines 453–482, 1097–1126).

For CDN embedding, set integrity on both JavaScript and CSS using their respective version-specific hashes (lines 1170–1189). On redirect return, configure AdyenCheckout with sessionId and submit details.redirectResult through submitDetails. Without a shopper return, wait for the webhook (lines 1316–1367).

Client callbacks report current status. Update orders from the standard AUTHORISATION webhook, matching merchantReference to the session request’s reference. Authorization alone cannot establish capture or settlement (lines 1369–1379, 1397–1445).

> [!info] Documentation changes
> The wiki identifies stronger WebView guidance in the 2026-12-27 capture. On 2026-09-15, Adyen discouraged WebViews in native apps and recommended native alternatives (line 36). On 2026-12-27, Adyen explicitly states that WebViews are unsupported during checkout (line 38). September did not establish support, so the wording cannot establish a reversal or its effective date.
>
> Both captures specify Checkout API v72 or later, a server library released on or after March 30, 2026 and Web Drop-in v6.30.0 or later. December adds v6.40.2 or later specifically for WCAG 2.2 conformance (2026-09-15 lines 44–54, 2026-12-27 lines 46–56). December separates newer and earlier SDK request examples and adds a Node.js JavaScript example (2026-09-15 lines 482–752, 2026-12-27 lines 484–1095). The earlier Go example still labels v10.4.0 while importing v9 packages (2026-09-15 lines 626–631, 2026-12-27 lines 969–974).
>
> The wiki’s summary of the 2026-09-15 guide overstated two redirect instructions. It implied that iframe hosting was required. Both guides impose the same-domain condition only if an iframe is used for a redirect flow (2026-09-15 line 35, 2026-12-27 line 37). The summary also suggested that both return parameters go to submitDetails. Both guides use sessionId to configure AdyenCheckout and pass only redirectResult inside details to submitDetails (2026-09-15 lines 996–1021, 2026-12-27 lines 1339–1364). These corrections concern the wiki’s earlier wording. The underlying instructions are unchanged.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 [[adyen]] guide describes a **Standard online-payments integration using Web Drop-in** within [[adyen-online-payments]]. Drop-in supplies the shopper-facing payment-method UI and client-side payment flow; the merchant still implements a payment server to create a Checkout session, a client website to mount Drop-in and handle redirects, and a webhook server for the payment outcome (raw lines 15–19, 42–68).

### Key takeaways · 2026-09-15

- **Version and setup gates:** The guide specifies Checkout API v72 or later for `/sessions`, a server-side library released March 30, 2026 or later, and Web Drop-in v6.30.0 or later. Its requirements table calls for Merchant admin and Manage API credentials Customer Area roles, an API credential/key and client key, default payment credential roles, a standard webhook with default event codes, and test-account/live-readiness preparation (raw lines 21–52). These are this guide's stated versions and preparations, not proof of live enablement.
- **Session and client boundary:** The payment server posts `/sessions`, passes `session.id` and `session.sessionData` to the website, and the client configures `AdyenCheckout` and mounts Drop-in. The request table describes `merchantAccount`, amount in minor units, `returnUrl`, merchant `reference`, shopper country, `channel: Web` and idempotency key, alongside shopper fields; examples cover multiple server languages (raw lines 56–68, 451–775, 803–958). The raw table marks `countryCode` and `shopperEmail` with required icons while describing a locale fallback and email as “strongly recommended”; do not resolve that inconsistency into an unconditional API-schema claim (raw lines 473–475).
- **Browser and redirect constraints:** The guide calls for same-domain iframe hosting for redirect flows, discourages native-app WebViews, requires client-side initialization under SSR, and says strict CSP can block native 3DS2 challenges unless adjusted or a redirect flow is selected. For redirects, the returning shopper's `sessionId` and `redirectResult` feed `submitDetails`; if the shopper never returns, rely on the webhook rather than assuming a browser result (raw lines 35–38, 973–1024).
- **Outcome authority:** Client `onPaymentCompleted`/`onPaymentFailed` callbacks and `resultCode` inform the shopper of current status. The server uses the standard `AUTHORISATION` webhook, matching `merchantReference` to the session `reference`; `success: true` and `success: false` indicate the authorization event outcome (raw lines 1026–1036, 1054–1134). A shown client result, session creation or authorization webhook is not proof of capture, settlement or merchant receipt.

### Detail locators · 2026-09-15

- Roles, credentials, embedding and CSP prerequisites: raw lines 21–40.
- Three-part architecture and end-to-end flow: raw lines 42–98.
- API-library examples, session headers/body, response and errors: raw lines 100–801.
- Adyen Web setup, global/Drop-in configuration and mount methods: raw lines 803–971.
- Redirect, shopper result and Drop-in error handling: raw lines 973–1052.
- Standard `AUTHORISATION` webhook and example outcomes: raw lines 1054–1134.

### Evidence boundary · 2026-09-15

This is a dated Web Sessions/Drop-in integration recipe. The example requests and webhooks are illustrative, not evidence of a live transaction. The guide's own field table contains conditional-versus-required wording tension, and its UI callbacks describe current shopper-facing status; use the server webhook for order-management outcome while keeping authorization distinct from later capture or settlement.

### Related · 2026-09-15

- [[adyen-online-payments]] — online-payment architecture and release context.
- [[source-adyen-docs-standard]] — Standard integration overview route.

## Raw Sources

- [[raw/adyen/docs/standard/integration/drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/standard/integration/drop-in/2026-09-15|Pinned Standard Web Drop-in guide, captured 2026-09-15]]
