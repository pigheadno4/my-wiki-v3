---
title: "Adyen Checkout API v72: POST /applePay/sessions"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/applePay/sessions"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/applePay/sessions/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/applePay/sessions/2026-09-15.md"
tags: [adyen, checkout, apple-pay, merchant-validation, api-reference]
---

## Overview

The 2026-12-27 Checkout API v72 TEST reference directs merchants with an API-only Apple Pay integration using Adyen’s Apple Pay certificate to call POST /applePay/sessions. The call retrieves the session data the merchant needs to complete Apple Pay merchant validation (lines 5–12, 42–48).

## Key takeaways

The request requires three strings. Use configuration.merchantName and configuration.merchantId from the /paymentMethods response for displayName and merchantIdentifier respectively. Set domainName to the domain configured for Apple Pay in Customer Area. It must match the web shop’s window.location.hostname (2026-12-27, lines 22–27).

The merchant can also send the validationURL string from Apple Pay’s onvalidatemerchant event. Adyen uses it to select the merchant session gateway. The China gateway for China UnionPay Apple Pay is an example. Omission selects the global Apple Pay gateway (line 28).

The optional Idempotency-Key header accepts a unique message identifier of up to 64 characters. Adyen recommends a UUID (lines 16–19). HTTP 200 indicates request success. The required data string contains Base64-encoded session data. The abbreviated example cannot establish completed merchant validation or payment authorization (lines 40–59).

> [!info] Documentation changes
> On 2026-09-15 the request table listed three required strings and gave no gateway selection rule (lines 22–27). On 2026-12-27 it retains those requirements and adds optional validationURL from Apple Pay’s onvalidatemerchant event. Adyen uses it to select the merchant session gateway and uses the global gateway when it is omitted (lines 22–28). The earlier wiki’s three-field summary describes the required fields only. It does not establish that other fields were prohibited or that September requests always used the global gateway. Both captures retain the same API-only Adyen-certificate scope, v72 TEST server and optional header (lines 5–19 in each). The basic request still omits validationURL, and the HTTP 200 schema and abbreviated response example are unchanged (2026-09-15, lines 29–58 and 2026-12-27, lines 30–59). The captures do not date a runtime rollout.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This captured [[adyen]] Checkout API reference describes `POST /applePay/sessions` for an API-only Apple Pay integration that uses Adyen's Apple Pay certificate. It returns Apple Pay session data for Apple Pay merchant/session validation. This is a merchant-validation session, distinct from a Checkout payment session and from a payment authorization. The captured server is `https://checkout-test.adyen.com/v72`; the `latest` URL does not establish a currently live latest version or live endpoint.

### Key takeaways · 2026-09-15

- The request table marks `displayName`, `domainName`, and `merchantIdentifier` required. It directs `displayName` to `configuration.merchantName` and `merchantIdentifier` to `configuration.merchantId` from `/paymentMethods`. The `domainName` is the domain configured for Apple Pay in Customer Area and must match the web shop's `window.location.hostname`.
- The optional `Idempotency-Key` header is described as a unique identifier of up to 64 characters, with a UUID recommended.
- HTTP 200 means the request succeeded. Its response table requires a Base64 encoded `data` string for completing Apple Pay merchant validation. The example contains abbreviated data; it does not prove completed validation, payment authorization, capture, settlement, merchant eligibility, or a live outcome.
- This captured page gives no error-response table or error examples. Consult the linked Apple Pay integration and error guidance for separate setup and diagnostics; do not infer failure codes from this endpoint's response example.

### Detail locators · 2026-09-15

- Endpoint purpose, certificate-specific scope, session validation and v72 TEST server: raw lines 5–12.
- Header and required request properties, including `/paymentMethods` origins and domain match: raw lines 16–27; illustrative body: lines 29–38.
- HTTP 200, required response `data` and abbreviated example: raw lines 39–58.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider-level Checkout architecture and Apple Pay guidance route.
- [[source-adyen-docs-payment-methods-apple-pay-api-only]] — API-only Apple Pay integration guide.
- [[source-adyen-docs-payment-methods-apple-pay-handle-apple-pay-errors]] — separate Apple Pay error guidance.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/applePay/sessions/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/applePay/sessions/2026-09-15|Checkout v72 POST /applePay/sessions capture]]
