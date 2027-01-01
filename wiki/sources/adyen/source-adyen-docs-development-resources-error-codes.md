---
title: "Adyen Error Codes and Messages"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/development-resources/error-codes"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/development-resources/error-codes/2026-12-27.md"
  - "adyen/docs/development-resources/error-codes/2026-09-15.md"
tags: [adyen, online-payments, api, error-handling]
---

## Overview

Adyen’s December 27 online-payments reference explains how to diagnose API errors using the non-2xx HTTP status, errorCode and message. The 422 example illustrates additional fields. Match the code, message and integration context because generic codes can have several causes (lines 17–59, 952–1035).

## Key takeaways

On Checkout API v72 or later, send car rental data in enhancedSchemeData.carRental for /payments (lines 709–712). On Checkout API v72 or later, SEPA Direct Debit zero-auth /sessions or /paymentMethods requests with amount.value equal to 0 no longer trigger 14_0408. Adyen evaluates transaction rules at zero (lines 1555–1559).

For 703, retry later or omit the idempotency-key header, forfeiting that protection. Check for duplicate submissions on 704. Throttle requests and wait briefly on 705 (lines 825–842). A payment can succeed without its intended split under 185 (lines 590–597).

Check recurring and stored-payment errors at lines 846–915 and 1491–1499. MOTO requires PCI validation. For Android UPI Collect, use UPI Intent or UPI QR instead (lines 1803–1823, 1895). For the likely deprecated combination in 15_023, remove threeDS2RequestData or use the native flow. Do not rely on redirect (lines 1995–1998).

Find Checkout errors at lines 1268–1901, 3DS2 at 1903–2014, Amazon Pay at 2016–2082, Apple Pay at 2084–2135, Google Pay at 2137–2170 and network tokens at 2172–2229.

> [!info] Documentation changes
> The 2026-09-15 catalog went from 205 to 213 without a car rental entry (lines 696–709). The 2026-12-27 catalog adds 209, directing Checkout API v72 or later /payments callers to move car rental data from additionalData to enhancedSchemeData.carRental (lines 709–712). Both captures advise throttling and waiting briefly for 705. December adds the authentication-only /payments per-account limit, HTTP 429 above it and the option to contact Support for a higher limit (2026-09-15 lines 830–833, 2026-12-27 lines 839–842). September gave only the generic 14_0408 message and the 14_0494 encrypted-card message (lines 1546–1548, 1886–1888). December identifies /sessions and /paymentMethods for 14_0408 and explains that on Checkout API v72 or later, SEPA Direct Debit zero-auth requests with amount.value equal to 0 no longer produce this error because Adyen evaluates transaction rules at zero. It associates 14_0494 with HTTP 422 when Adyen cannot decrypt paymentMethod card details in /storedPaymentMethods (lines 1555–1559, 1899–1901). September’s Google Pay section ended with token reuse (lines 2142–2147). December retains that warning and adds OR_BIBED_11 for missing Google approval, covering registration, production access and the eu.adyen.link domain check specifically for merchants offering Google Pay through Pay by Link (lines 2157–2172). Recurring timeouts, stored-detail diagnostics and the MOTO PCI restriction remain unchanged (2026-09-15 lines 848–878, 1482–1490, 1790–1810, 2026-12-27 lines 857–887, 1491–1499, 1803–1823). These documentation additions do not establish rollout dates or merchant eligibility.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen development-resources snapshot is a diagnostic catalog for API errors in an online-payments integration. It identifies generic codes that any integration can receive and codes tied to Checkout, 3DS2, Amazon Pay, Apple Pay, Google Pay, and network tokens. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- For the page's described error response, a non-`2xx` HTTP status accompanies `errorCode` and `message`; its example also illustrates `status`, `errorType`, and `pspReference`. The example is illustrative, not a promise that every response has every field. Use [[source-adyen-docs-development-resources-response-handling]] for HTTP request handling and payment-outcome boundaries.
- Look up the exact code and message in the relevant section. Several codes have more than one possible cause, including generic `000` and `905`; a code alone does not uniquely diagnose the request or merchant configuration. The catalog's causes and solutions are scoped to their particular code, flow, or payment method.
- Consequential split warning: under generic `185`, an invalid or missing `splitPayment` in `additionalData` can leave a modification without a valid split even when the payment goes through. Do not infer that payment success proves the split was applied.
- Idempotency warning: generic `703` describes an unavailable comparison data store and suggests retrying later or omitting the `idempotency-key` header. Omitting the header removes that request's idempotency guard; consult [[adyen-api-idempotency]] for the retry boundary. Generic `704` covers an already processed or in-progress request, while `705` is rate limiting.
- Checkout `14_0475` says a MOTO payment cannot be processed until that integration's PCI compliance has been validated; the page directs the merchant to Adyen Support. Checkout `14_0493` states that UPI Collect transactions on Android are no longer supported and directs use of UPI Intent or UPI QR. These are code-specific snapshot statements, not proof of current merchant enablement.
- 3DS2 `15_023` flags a likely deprecated-flow combination of `threeDS2RequestData` and `threeDS2InMDFlow`; the page says to remove the object or use the native flow rather than rely on redirect.

### Detail locators · 2026-09-15

- Purpose, online-payments requirement, example error response, and field descriptions: lines 15–48.
- Generic code catalog and code-specific cause/solution entries: `## Generic error codes`, lines 50–1258; `185` split behavior at lines 588–595; `703`–`705` at lines 816–833; `905` configuration variants at lines 943–1026.
- Checkout code catalog: `## Checkout error codes`, lines 1259–1887; channel-specific `returnUrl` diagnosis at `14_0391`, lines 1458–1468; authentication-only `14_0392` at lines 1472–1474; MOTO PCI block `14_0475` at lines 1790–1810; Android UPI Collect `14_0493` at line 1882.
- 3DS2 code catalog: `## 3DS2 error codes`, lines 1888–2000; `15_023` deprecated-flow warning at lines 1980–1983.
- Payment-method and token catalogs: Amazon Pay lines 2001–2068, Apple Pay lines 2069–2121, Google Pay lines 2122–2146, and network tokens lines 2147–2204.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-online-payments]] — online-payments concept and reciprocal source route.
- [[adyen-api-idempotency]] — qualified retry and duplicate-request handling for `703` and `704`.
- [[source-adyen-docs-development-resources-response-handling]] — HTTP status and error-field interpretation.

## Raw Sources

- [[raw/adyen/docs/development-resources/error-codes/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/development-resources/error-codes/2026-09-15|Adyen error codes and messages (2026-09-15)]]
