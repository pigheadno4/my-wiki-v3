---
title: "Adyen Cards in Flutter Components (Sessions and Advanced)"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/flutter-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cards/flutter-component/2026-12-27.md"
  - "adyen/docs/payment-methods/cards/flutter-component/2026-09-15.md"
tags: [adyen, cards, flutter, components, online-payments, tokenization]
---

## Overview

The December 27, 2026 Adyen guide covers adding cards to an existing Flutter Components Sessions or Advanced integration. Add cards in Customer Area first. Basic card acceptance requires no extra card-specific fields on /sessions or /payments and no extra Component configuration. Initialize and show the Sessions Component or add the required Advanced callbacks (lines 23–59, 81–87).

## Key takeaways

For credit card installments, Sessions requires installmentOptions.values on /sessions and ignores client-side installment settings. Advanced uses installmentConfiguration with default or brand-specific options or both. Each installment count must exceed one in Advanced (lines 2488–2518).

To separate debit and credit forms, set splitCardFundingSources to true on /sessions or Advanced /paymentMethods, supported from Checkout API v53 for Advanced. For Sweden, set countryCode to SE for debit-first display. Adyen strongly recommends 3D Secure and automatic capture for combo-card debit transactions (lines 89–187).

Adyen strongly recommends explicit shopper permission for future recurring charges. Sessions examples use askForConsent. The recurring.token.created webhook reports token creation. Advanced storage instructions name showStorePaymentField, while the configuration table names showStorePaymentMethodField (lines 72, 197–230, 549–555, 890–898).

Before live payments, test with test cards, add accepted cards in live Customer Area, assess PCI DSS compliance and submit Self-Assessment Questionnaire A (lines 2562–2572).

> [!warning] Contradiction
> Conflict within both captures persists over the Advanced storage switch. The configuration table names showStorePaymentMethodField and the token creation instructions name showStorePaymentField (2026-09-15 lines 70, 838 and 2026-12-27 lines 72, 896). The earlier warning about inconsistent Sessions consent examples applies only to September. On 2026-09-15, curl used askForConsent while Java, PHP and other examples used enabled (lines 227, 253, 292, 336, 446, 477, 504). On 2026-12-27, the examples consistently use askForConsent (lines 230, 263, 302, 358, 400, 438, 476, 506, 535). Explicit permission remains strongly recommended (September line 198 and December line 201). September's optional configuration table omitted installments and its recurring examples led directly to testing (lines 59–76, 2305–2312). December adds installmentConfiguration and separate instructions for server-controlled Sessions options and client-controlled Advanced options (lines 75, 2488–2560). This documents configuration without establishing when support began. The Advanced split response and one-click stored token field remain unchanged (September lines 145, 1262–1272 and December lines 148, 1350–1360).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] guide adds cards to an **existing Flutter Components integration**. It splits server ownership between Sessions (`/sessions`) and Advanced (`/payments`), with cards added in Customer Area before starting either route. The page says cards need no additional card-specific request fields or mandatory Component configuration on top of those parent flows; optional card controls and tokenization are separate. Its code blocks use test endpoints and versioned examples, not a complete or proven live implementation. See [[adyen-online-payments]] and [[adyen-tokenization]].

### Key takeaways · 2026-09-15

- Sessions requires an existing Flutter Components Sessions flow and added cards; Advanced requires its own existing Flutter Components flow and added cards. The page's basic request/configuration statements are scoped to each parent flow. Sessions then initializes/shows the Component; Advanced adds its required callbacks. See raw lines 21–84.
- Optional UI controls include cardholder name, address, CVC, supported card types, storage choice and stored-card CVC. `onBinLookup` requires at least 11 entered digits and returns brands; `onBinValue` returns the first six and requires a client key. Debit/credit splitting is set in server requests (`/sessions` or Advanced `/paymentMethods`, the latter labeled Checkout API v53+); country and amount examples are illustrative. Combo-card 3DS and automatic capture are **strong recommendations**, while the Sweden debit-first statement is the page's dated local-legislation claim. Co-badged display and brand recognition are separately described. See raw lines 59–192.
- For recurring card use, the page lists one-click, subscription and unscheduled card-on-file. It **strongly recommends** explicit shopper permission for future recurring charges, rather than declaring it a universal mandatory field. Sessions storage examples show `storePaymentMethodMode` as both `askForConsent` and `enabled`; do not treat these differing examples as one identical consent behavior. A created token is reported by `recurring.token.created` webhook, which is token evidence, not payment authorization or settlement. Checkout API v69-or-earlier has its own `enableStoreDetails` checkbox route. See raw lines 194–525.
- Advanced storage text names `showStorePaymentField`, while the optional configuration table names `showStorePaymentMethodField`; this captured page does not reconcile those names. Its zero-amount `/payments` examples use `test_` encrypted-card placeholders, `Ecommerce`, `CardOnFile` and storage parameters; they are test examples, not permission to submit raw card data or a guarantee that a token was stored. Advanced stored-card display first uses the same `shopperReference` in `/paymentMethods`; later card-token examples use `storedPaymentMethodId` and distinguish CardOnFile, Subscription and UnscheduledCardOnFile. The one-click examples use `ContAuth` even while labeled one-click; verify the intended shopper-initiated versus subsequent-payment model against the dedicated tokenization guide. See raw lines 832–2308.
- Before live card payments, the guide says to test, add accepted cards in live Customer Area, assess PCI DSS compliance and submit the required Self-Assessment Questionnaire A. These stated gates do not establish actual compliance, merchant enablement, successful 3DS, authorization, capture or settlement. See raw lines 2310–2320.

### Detail locators · 2026-09-15

- Flow prerequisites and no-additional-card-fields/configuration statements: raw lines 21–84.
- Optional configuration, BIN callbacks, debit/credit split, combo/co-badged behavior: raw lines 59–192.
- Sessions token creation, conflicting consent examples and token webhook: raw lines 194–525; Sessions one-click examples: raw lines 527–830.
- Advanced storage-field mismatch, test-only creation examples, stored-card lookup, CardOnFile/subscription/unscheduled examples: raw lines 832–2308.
- Test-to-live and PCI checklist: raw lines 2310–2320.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[adyen-tokenization]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/flutter-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cards/flutter-component/2026-09-15|Cards Flutter Component guide, 2026-09-15 capture]]
