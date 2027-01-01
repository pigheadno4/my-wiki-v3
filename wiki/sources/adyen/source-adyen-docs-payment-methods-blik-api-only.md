---
title: "BLIK for API only | Adyen Docs"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/blik/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/blik/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/blik/api-only/2026-09-15.md"
tags: [adyen, blik, api-only, one-click, tokenization]
---

## Overview

The December 27, 2026 guide covers BLIK with a six-digit code and BLIK OneClick on a merchant-built API-only checkout. It states that all Checkout API versions work. Add BLIK in the test Customer Area before starting. For OneClick, contact BLIK for certification and enablement before implementation (lines 19–29).

## Key takeaways

For code payments, request PL and PLN in `/paymentMethods`, including the amount in minor units. Send `paymentMethod.type` set to `blik` and the shopper’s `paymentMethod.blikCode` in `/payments` (lines 33–53).

For initial OneClick consent, include the code, `shopperReference`, `shopperInteraction` set to `Ecommerce`, `storePaymentMethod` set to `true` and `recurringProcessingModel` set to `CardOnFile`. After the initial payment succeeds, associate the token with the shopper using `recurring.token.created` (lines 819–831, 1286–1296).

For returning shoppers, retrieve saved accounts by `shopperReference`, display their labels and submit the selected `id` as `paymentMethod.storedPaymentMethodId` with `ContAuth` and `CardOnFile`. Remove disabled tokens and never offer or reuse them (lines 774–817, 1218–1240, 1288–1298).

On `Pending`, show the waiting screen while the shopper completes payment in the app. Use `AUTHORISATION` to determine the outcome. Test with `999000` and add BLIK in the live Customer Area before live acceptance (lines 718–772, 1242–1284, 1300–1313).

> [!warning] Contradiction
> Conflict in stored-method discovery. On 2026-09-15, the code tab conditioned stored BLIK on prior signup, but the OneClick tab described a stored method unconditionally and gave inconsistent issuer-label casing (lines 43, 418–428, 517–529). On 2026-12-27, the OneClick tab says the response includes `storedPaymentMethods` if the shopper has saved BLIK OneClick methods. Each entry has an issuer `label` and token `id`. The guide leaves the array’s presence or absence unspecified when the shopper has no saved BLIK methods (lines 46, 774–817, 1288–1290).
>
> September described consent and token creation without a separate later-payment request (2026-09-15 lines 430–463, 509–515). December adds initial `Ecommerce`, subsequent `ContAuth` with the selected token and `CardOnFile`, nested token webhook fields and mandatory removal of disabled tokens (2026-12-27 lines 819–831, 1218–1240, 1286–1298). The December discovery example lists `Ecommerce` even though the later-payment instructions specify `ContAuth` (lines 798–800, 810–812, 1220, 1290). December corrects the missing curl comma but retains inconsistent string and boolean storage flags across examples (2026-09-15 lines 450–453 and 2026-12-27 lines 842–846, 889–898). The omission of September’s explicit webhook enablement reminder does not establish automatic enablement (2026-09-15 line 509 and 2026-12-27 lines 1286–1298).
>
> September’s OneClick certification instruction appeared under going live. December also places it before implementation (2026-09-15 lines 21–26, 540–545 and 2026-12-27 lines 23–29, 1308–1313). Both retain the code flow, app completion, webhook outcome and separate test and live setup (2026-09-15 lines 25–50, 362–416, 465–507, 532–545 and 2026-12-27 lines 27–53, 718–772, 1242–1284, 1300–1313).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 snapshot of an Adyen BLIK API-only add-on covers a merchant-built payment form, BLIK with a shopper-entered six-digit code, and a BLIK One Click consent/token route. It assumes an existing API-only integration, says BLIK works with all Checkout API versions, and requires BLIK to be added in the test Customer Area before testing. Its `/paymentMethods` discovery and `/payments` instructions use PL and PLN (raw lines 17–26, 28–50, 418–441).

### Key takeaways · 2026-09-15

- For BLIK with code, the form offers BLIK and collects `blikCode`. The merchant requests `/paymentMethods` with `countryCode: PL` and a PLN amount, then sends `paymentMethod.type: blik` and the entered six-digit `paymentMethod.blikCode` in `/payments` (raw lines 28–50). The v68 curl payload and versioned language-library blocks are examples, not a minimum API-version requirement (raw lines 25, 52–360).
- The documented `/payments` response is `Pending` with an `action` for a waiting screen while the shopper completes the payment in the BLIK app. The `AUTHORISATION` webhook's success field supplies the later success or failure outcome; `Pending` is not authorization success. A `Refused` response can occur, for example, with an incorrect code (raw lines 362–404).
- The One Click tab asks `/paymentMethods` for a shopper reference and describes a recognizable issuer label. To request consent for later code-free payments, it lists `shopperReference`, `storePaymentMethod: true`, and `recurringProcessingModel: CardOnFile` on a code-bearing initial `/payments` request. After shopper consent, it says a separately enabled Recurring tokens life cycle webhook of type `recurring.token.created` carries `storedPaymentMethodId`, `eventId`, and `shopperReference` (raw lines 418–441, 509–517). This section does not give a distinct subsequent code-free `/payments` payload.
- The One Click tab has internal tensions: the earlier BLIK-with-code discovery text makes stored BLIK conditional on prior signup, but the One Click text states `storedPaymentMethods.type: blik` unconditionally; the prose names `additionalData.BLIK.APP_LABEL` while the example shows `Blik.APP_LABEL`. Its curl sample omits a comma after `recurringProcessingModel` and quotes `storePaymentMethod` as a string despite the prose's `true`; do not copy that sample as validated JSON (raw lines 43, 426, 450–453, 517–529).
- The code route says to use test code `999000`, meet BLIK guidelines, and test end to end; BLIK must be added in live Customer Area before live acceptance. The One Click live instructions additionally say to seek BLIK certification and enablement (raw lines 406–416, 532–545).

### Detail locators · 2026-09-15

- API-only prerequisite and test Customer Area setup: raw lines 21–26.
- BLIK-with-code form, discovery, request and versioned examples: raw lines 28–50, 52–360.
- Pending/action response, waiting screen and asynchronous authorization outcome: raw lines 362–404.
- BLIK One Click discovery, consent request, example limitations and token webhook: raw lines 418–529.
- Route-specific test and live gates: raw lines 406–416, 532–545.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[adyen-tokenization]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/blik/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/blik/api-only/2026-09-15|BLIK for API only, fetched 2026-09-15]]
