---
title: "Adyen Uplift integration and data requirements"
type: source
date_ingested: 2026-10-22
original_format: webpage
canonical_url: "https://docs.adyen.com/uplift/uplift-requirements"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/uplift/uplift-requirements/2026-12-27.md"
  - "adyen/docs/uplift/uplift-requirements/2026-09-15.md"
tags: [adyen, uplift, online-payments, risk, tokenization, authentication]
---

## Overview

The 2026-12-27 Adyen Uplift guide requires a Web online-payments integration. Integrators must enable and accept webhooks. It recommends Web Drop-in or Components v6 with Sessions or Advanced flow and Checkout API v71 or later. Web API-only v71 or later supports encrypted or raw card data. Raw-card processing through Web API-only carries additional PCI requirements (lines 29–37).

## Key takeaways

Protect requires Adyen’s risk engine. Tokenize requires Adyen tokenization and recommends switching from RECURRING_CONTRACT to token lifecycle webhooks (lines 45–49). Authenticate requires 3D Secure 2. Sessions includes support. The recommended Advanced Web API-only implementation includes handling the threeDS2 additional action (lines 50–64).

Optimize requires co-badged card support. Web Drop-in and Components require at least v6.16.0, with v6.18.1 recommended. Web API-only integrators processing raw card details use /cardDetails (lines 65–67). When submitting level 2 or 3 Enhanced Scheme Data for qualifying US domestic payments on specific card schemes, use enhancedSchemeData.levelTwoThree, except that Checkout API v71 /sessions uses additionalData.enhancedSchemeData (line 119).

Personalize requires the latest Web Drop-in or Components v6, or Web API-only Advanced flow. Provide at least shopperEmail. Advanced flows require shopperConversionId to link /paymentMethods and /payments. Components and Advanced Web API-only must preserve the returned payment-method order (lines 68–91, 112). Uplift data requirements differ from basic payment-request requirements (lines 95–117).

> [!info] Documentation changes
> On 2026-09-15, line 119 listed additionalData.enhancedSchemeData for Optimize level 2 or 3 Enhanced Scheme Data and referenced /sessions and /payments. On 2026-12-27, line 119 lists enhancedSchemeData.levelTwoThree for those requests and explicitly directs integrators to use additionalData.enhancedSchemeData instead for Checkout API v71 /sessions. Both captures limit availability to qualifying US domestic payments and specific card schemes. Neither specifies a separate business eligibility test, an effective migration date or universal rejection of the earlier field. Web integration, webhook and module guidance remains unchanged (2026-09-15 lines 29–91 and 2026-12-27 lines 29–91).
>
> The wiki summary of the 2026-09-15 capture overstated the scope of browserInfo, checkoutAttemptId and paymentMethod by describing them generally as Advanced-flow requirements. Both guides specify Advanced Web Drop-in and Web Components for those instructions (2026-09-15 lines 106, 108–109 and 2026-12-27 lines 106, 108–109). Personalize’s shopperConversionId requirement expressly includes Advanced Web API-only as well (2026-09-15 line 112 and 2026-12-27 line 112).

## Related

- [[adyen]] · [[adyen-uplift]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured [[adyen]] page (metadata last modified 2019-09-06) maps **general, module-specific and payment-request data requirements or recommendations** for [[adyen-uplift]]. It covers Web online-payment integrations and the Protect, Tokenize, Authenticate, Optimize and Personalize modules. These are conditions for using or improving Uplift, not evidence that a merchant's module is enabled or has improved results (raw lines 15–25, 39–41, 93–97).

### Key takeaways · 2026-09-15

- **General Web gate and versioned routes:** The page asks for a Web online-payments integration and enabled/accepted webhooks. It recommends Web Drop-in or Components v6 with Sessions or Advanced flow and Checkout API v71 or later; it also lists Web API-only with encrypted or raw card data on v71+ as supported. Raw-card Web API-only processing carries additional PCI requirements (raw lines 23–37). These are the captured page's version statements, not a current support matrix.
- **Module gates differ:** Protect requires Adyen's risk engine; premium settings and fraud-data collection are recommended. Tokenize requires Adyen tokenization; network-token products, Real Time Account Updater and token-lifecycle webhooks are recommended. Authenticate requires 3D Secure 2 and gives Sessions versus Advanced implementation paths, including native/redirect choices and Web API-only additional-action handling (raw lines 39–64). Its EEA/UK regulatory language is a dated provider description, not current legal advice.
- **Optimize and Personalize conditions:** Optimize requires co-badged-card support, with Web Drop-in/Components minimum v6.16.0 and recommended v6.18.1; Web API-only raw-card integrations use `/cardDetails`. Auto Rescue and more payment methods are recommendations. Personalize requires the listed v6 Web Drop-in/Components or Web API-only routes, shopper data including at least `shopperEmail`, and for Advanced flows a shopper-conversion identifier tying `/paymentMethods` to `/payments`; Components must retain the returned payment-method order (raw lines 65–91).
- **Do not confuse API validity with Uplift conditions:** The text distinguishes fields required for a payment request to work (`amount`, `reference`, and table entries `merchantAccount`/`returnUrl`) from shopper fields that are not needed for the request to work but are recommended or marked “must be included” for Uplift/module/flow purposes (raw lines 93–117). Conditional examples include partner `applicationInfo`, Advanced-flow `browserInfo`/`checkoutAttemptId`/`paymentMethod`, API-only Protect `riskData.clientData`, Tokenize recurring/storage fields and Personalize `shopperConversionId`. The table's blanket “must be included” wording for `shopperEmail` and `shopperIP` should be read with the preceding API-functionality qualification and Sessions auto-collection note, not generalized into an unconditional API schema rule (raw lines 95–117).
- **Additional context remains qualified:** The table lists optional/contextual `accountInfo`, billing address, country, birth date, line items, order reference, holder name, locale and phone. Enhanced Scheme Data is limited to qualifying US domestic transactions and card schemes (raw lines 118–128). More submitted data is framed as improving recommendations, not a guaranteed conversion, fraud or authentication outcome (raw lines 19, 93–97).

### Detail locators · 2026-09-15

- General integration/webhook/PCI prerequisites: raw lines 23–37.
- Per-module Protect, Tokenize, Authenticate, Optimize and Personalize gates: raw lines 39–91.
- Payment-request versus Uplift data distinction and field-by-flow table: raw lines 93–128.

### Evidence boundary · 2026-09-15

This is a captured provider requirements/recommendations page with older modification metadata. It cannot establish a merchant's live module activation, PCI or regulatory compliance, payment authorization, or measured uplift. Preserve the difference between **required**, **recommended**, and flow-conditional fields; the page's own shopper-field prose and table use different senses of “must” (raw lines 93–117). Current product eligibility or legal obligations need fresh provider and appropriate legal review.

### Related · 2026-09-15

- [[adyen-uplift]] — five-module product route.
- [[adyen-online-payments]] — underlying Web integration.
- [[adyen-risk-management]] — Protect risk context.

## Raw Sources

- [[raw/adyen/docs/uplift/uplift-requirements/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/uplift/uplift-requirements/2026-09-15|Pinned Uplift requirements page, captured 2026-09-15]]
