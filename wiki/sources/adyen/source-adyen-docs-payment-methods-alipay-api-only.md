---
title: "Adyen Alipay API-only integration"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/alipay/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/alipay/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/alipay/api-only/2026-09-15.md"
tags: [adyen, alipay, api-only, web, online-payments]
---

## Overview

The December 27 guide covers adding Alipay to an existing Web Advanced API-only integration. The merchant must add Alipay in Customer Area and support redirect actions. The shopper selects Alipay in the merchant’s form, and the existing integration handles the redirect (lines 19–38).

## Key takeaways

Use the listed countryCode and amount.currency values for /paymentMethods (lines 46–53). The NL/EUR TEST examples and alipay response establish neither merchant eligibility nor a minimum Checkout API version. The curl command lacks a continuation after -X POST (lines 55–356).

The high-level steps mention shopper details and additional item information, but the specific sections say the form needs no shopper information and /payments needs no extra Alipay parameters (lines 35–42, 358–360).

Adding Alipay in the test Customer Area enables the Adyen Payment Simulator by default. The tester starts a redirect payment and selects an outcome. After the shopper returns, the Advanced integration calls /payments/details. The tester verifies outcome handling and checks the test Payment list. The simulator omits the Alipay app or website journey (lines 366–377).

Direct testing uses a live minimal payment with an Alipay wallet linked to a credit or debit card. Check the live Payment list. The merchant must request Alipay in the live Customer Area before accepting live payments (lines 379–388).

> [!warning] Contradiction
> Conflict within both captures persists. The high-level steps describe collecting shopper details and including item information, while the specific sections say no shopper information is needed in the form and no extra Alipay parameters are needed for /payments (2026-09-15 lines 31–40, 85–87 and 2026-12-27 lines 33–42, 358–360). On 2026-09-15, lines 89–97 recommended live wallet penny tests. On 2026-12-27, lines 362–388 present direct live testing as one of two options and add simulator setup, Advanced redirect completion and tester verification in the test environment. The live Customer Area request remains necessary. Web Advanced API-only prerequisites and discovery lists are unchanged (2026-09-15 lines 23–29, 44–51 and 2026-12-27 lines 25–31, 46–53). December adds TEST library examples alongside curl. Both curl samples lack a continuation after -X POST and use amount.value. The new Python and Ruby examples put value at the top level, while the other library examples show only currency in amount. These differences do not establish a schema change (2026-09-15 lines 53–70 and 2026-12-27 lines 55–343).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] guide, modified and captured 2026-09-15, adds Alipay to an existing **Advanced API-only integration** whose linked main flow is Web. It covers `/paymentMethods` discovery filters, merchant-built selection UI, `/payments` and redirect handoff, then live-request and penny-test guidance. See [[adyen-online-payments]] and [[source-adyen-docs-payment-methods-alipay|Alipay overview]] for the separate outside-China merchant-processing boundary. This page's method response and examples do not prove current eligibility, final authorization, capture or settlement. See primary raw lines 15–29 and 44–97.

### Key takeaways · 2026-09-15

- Prerequisites are an existing Web-linked Advanced API-only integration, `action.type: redirect` handling, and Alipay added in Customer Area. The shopper chooses Alipay in the merchant-built UI; the existing integration handles the redirect. The page does not itself specify app deep links, a return callback, webhook/final-result handling or a Checkout API minimum. See raw lines 23–40 and 99–101.
- For `/paymentMethods`, the page lists eligible `countryCode` values **AT, AU, BE, BG, CA, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GR, HK, HR, HU, ID, IS, IT, JP, KR, LT, LU, LV, MT, MY, NL, NO, NZ, PH, PL, PR, PT, RO, SE, SG, SI, SK, TH, TW, US, VN**, and `amount.currency` values **AUD, CAD, CHF, DKK, EUR, GBP, HKD, JPY, MYR, NOK, NZD, SEK, SGD, THB, USD** to include Alipay in the response. This is a source-dated discovery list, not approval for every country/currency pair or merchant. The TEST `/v72/paymentMethods` NL/EUR request and `alipay` response are examples, not a required API version or observed live availability. See raw lines 44–83.
- The page's **How it works** steps say the shopper enters details in the payment form and that the request includes extra item information; its specific **Build your payment form** section says no shopper information needs collecting, and its **/payments** section says no extra Alipay parameters are needed. These statements conflict. Keep the specific Alipay-only field guidance qualified; base Advanced request fields still come from the main flow, and the high-level steps do not establish required item fields. See raw lines 31–40 and 85–87.
- The curl example has `-X POST` without a continuation before the next `-d` line, so its shown shell command is not paste-ready. It also includes an `idempotency-key` as an example; this page does not say that header is an Alipay-specific requirement. See raw lines 53–70.
- The guide recommends live penny tests with an Alipay wallet/card and viewing payment details in **live Customer Area**. It says a live Customer Area request for Alipay is required before accepting live payments. This is provider configuration guidance; no actual account, wallet, card or financial operation is performed here, and the guide does not show a final webhook, capture or settlement. See raw lines 89–97.

### Detail locators · 2026-09-15

- **Advanced Web API-only prerequisites, redirect and high-level/form conflict:** raw lines 19–40.
- **Country/currency method-discovery list and versioned TEST samples:** raw lines 44–83.
- **No-extra-Alipay `/payments` fields and live setup:** raw lines 85–101.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-alipay]]
- [[adyen-payment-testing]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/alipay/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/alipay/api-only/2026-09-15|Alipay API-only — captured 2026-09-15]]
