---
title: "Adyen Card Component for iOS"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/ios-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cards/ios-component/2026-12-27.md"
  - "adyen/docs/payment-methods/cards/ios-component/2026-09-15.md"
tags: [adyen, cards, ios, components, online-payments, tokenization]
---

## Overview

The December 27, 2026 guide adds cards to an existing Adyen iOS Components Sessions or Advanced integration. Add cards in Customer Area first. Basic requests need no extra card-specific fields. Sessions is the default from Components v5.0.0. The v5 configuration example and v4.x instructions differ, but both optional form tables list the same fields and defaults (lines 21–97).

## Key takeaways

To separate debit and credit, set splitCardFundingSources to true in server POST /sessions or Advanced POST /paymentMethods with Checkout API v53 or later. For Sweden, countryCode SE puts debit first. Adyen recommends 3D Secure and automatic capture for combo-card debit transactions. The Component attempts brand recognition and lets cardholders choose among supported co-badged brands (lines 99–207).

Adyen strongly recommends explicit shopper permission for future recurring payments. Sessions one-click token creation examples use askForConsent. For Checkout API v69 or earlier, use enableStoreDetails for the Sessions storage checkbox (lines 209–569). Advanced instructions specify showsStorePaymentMethodField true, but Swift shows false (lines 904–926). The token webhook, stored-card lookup and subsequent payment examples appear separately (lines 1351–2524).

For installments, v5+ requires values in /sessions installmentOptions. The v4 maximum-month description starts at two but its example includes one (lines 2526–2586). Before live payments, test with test cards, add cards in live Customer Area, assess PCI DSS compliance and submit Self-Assessment Questionnaire A (lines 2588–2598).

> [!warning] Contradiction
> Conflict persists in the Advanced iOS storage instructions. Both 2026-09-15 lines 857–869 and 2026-12-27 lines 914–926 specify showsStorePaymentMethodField true to display the checkbox but show false in Swift. Neither snippet establishes that the shopper sees a storage choice. Both passages say that when the shopper selects the checkbox, didSubmit includes data.storePaymentMethod for the payment request. They leave the unselected case unspecified.
>
> The Sessions one-click token creation examples changed. On 2026-09-15, Java, PHP, C#, Python, Ruby and TypeScript used enabled (lines 268, 307, 351, 461, 492, 519), while curl, JavaScript and Go already used askForConsent (lines 242, 392, 424). On 2026-12-27, all nine examples use askForConsent or its enum equivalent (lines 244, 277, 316, 372, 414, 452, 490, 520, 549). The revised examples do not establish a new API default, a mandatory consent mode or removal of enabled. Both captures strongly recommend explicit shopper permission for future recurring payments and retain the Sessions checkbox guidance for Checkout API v69 or earlier (2026-09-15 lines 211, 536–540 and 2026-12-27 lines 213, 565–569).
>
> Both captures distinguish v5 configuration from v4.x setup while listing identical optional form fields and defaults for v5.0.0 or later and v4.10.3 or earlier (2026-09-15 lines 48–95 and 2026-12-27 lines 50–97). The Advanced token webhook, stored-card lookup and subsequent payment models remain unchanged (2026-09-15 lines 1264–1312, 1645–1672, 1997–2024 and 2026-12-27 lines 1351–1399, 1762–1789, 2144–2171).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] guide, modified and captured 2026-09-15, adds the Card Component to an **existing iOS Components integration**. It distinguishes server-side **Sessions** and **Advanced** flows; both require cards added in Customer Area. It covers card form configuration, debit/credit separation, brand choice, tokenization and installments. The examples are test-environment illustrations across multiple Checkout API and server-library versions, not a single verified integration or proof of live merchant eligibility, PCI status, authorization, capture or settlement. See [[adyen-online-payments]] and [[adyen-tokenization]].

### Key takeaways · 2026-09-15

- The page says no extra card-specific fields are needed for the basic API request. It calls `/sessions` the default with **iOS Components v5.0.0 or later** and routes additional-use-case `/payments` requests separately. Its v5+ card configuration object and v4.x no-required-card-specific-integration wording differ; optional cardholder, CVC, billing-address and regional fields are versioned form options, not an unconditional requirement to collect them. See raw lines 21–95.
- Debit and credit forms can be separated with server-side `splitCardFundingSources: true` in `/sessions`, or in Advanced `/paymentMethods` with **Checkout API v53+**. The Netherlands/EUR test requests are examples. For combo-card debit transactions the page **recommends** 3D Secure and automatic capture; its Sweden section says `countryCode: SE` displays Debit Card first. These are scoped page statements, not a legal determination or evidence of authentication or capture. See raw lines 97–197.
- While a shopper enters card details, the Component attempts brand recognition and renders the corresponding security-code field when successful. For applicable co-badged cards the page says it displays supported brands and lets the cardholder choose. This form behavior does not itself validate an authorization. See raw lines 199–205.
- Cards route to one-click, subscription and unscheduled card-on-file tokenization. The page **strongly recommends** explicit shopper permission for future recurring payments; it does not phrase that recommendation as a universal API rule. Sessions tokenization is stated as supported from Components v5.0.0; the example `/sessions` request uses `storePaymentMethodMode: askForConsent`, while several language-library examples use `enabled`. For Checkout API v69 or earlier it points to `enableStoreDetails` to show a storage checkbox. A created-token webhook supplies `storedPaymentMethodId`; token creation, shopper consent and later payment outcomes remain distinct. See raw lines 207–542.
- Advanced flow is described as default for Components v4.10.0 and earlier. Its instructions say set `showsStorePaymentMethodField` **true** to show a shopper checkbox, but the adjacent Swift example sets it **false**. Do not copy that snippet as proof of a consent-enabled UI. The `didSubmit` text says a selected checkbox contributes `data.storePaymentMethod` to the payment request. Advanced examples include `test_` encrypted-card placeholders and test endpoints; these are not production card-data handling instructions. See raw lines 847–888 and 1259–1282.
- The Advanced stored-card route uses the same `shopperReference` in `/paymentMethods`, takes `StoredCardPaymentMethod` from the response's `stored` array, and passes it into the Card Component. The later one-click, subscription and unscheduled examples distinguish `CardOnFile`, `Subscription` and `UnscheduledCardOnFile`; they show token IDs and server `/payments` requests, not successful payments. See raw lines 1264–2347.
- Installments differ by version: v5+ describes `/sessions` `installmentOptions` with a required `values` row and optional `preselectedValue`/`plans`; v4.x describes `InstallmentOptions` and `InstallmentConfiguration`. The v4 `maxInstallmentMonth` prose says options start at 2, then its example includes 1, so the minimum option is unresolved in this snapshot. See raw lines 2349–2409. Before live card payments the page calls for test-card testing, live Customer Area card setup, PCI DSS assessment and submission of Self-Assessment Questionnaire A. Test `test_` details or local validation do not establish those steps were completed. See raw lines 2411–2421.

### Detail locators · 2026-09-15

- **Flow prerequisites, API endpoint selection, iOS v5/v4 configuration and optional fields:** raw lines 21–95.
- **Funding-source split, combo cards, Sweden, brand and co-badged behavior:** raw lines 97–205.
- **Sessions token creation, shopper-permission recommendation, API-v69 checkbox path and one-click examples:** raw lines 207–846.
- **Advanced storage-checkbox conflict, test placeholders, token webhook and stored-card UI:** raw lines 847–1282.
- **Advanced token payment examples by recurring model and server-library versions:** raw lines 1284–2347.
- **Installment version branches, example conflict, testing and live prerequisites:** raw lines 2349–2421.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[adyen-tokenization]]
- [[adyen-pci-dss-compliance]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/ios-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cards/ios-component/2026-09-15|Adyen iOS Card Component guide — captured 2026-09-15]]
