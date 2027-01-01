---
title: "Adyen Level 2/3 enhanced scheme data for card payments"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/enhanced-scheme-data/l2-l3"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cards/enhanced-scheme-data/l2-l3/2026-12-27.md"
  - "adyen/docs/payment-methods/cards/enhanced-scheme-data/l2-l3/2026-09-15.md"
tags: [adyen, cards, enhanced-scheme-data, level-2, level-3]
---

## Overview

Adyen’s December 27, 2026 guide covers Level 2 purchase and tax data and Level 3 line-item details for eligible US Mastercard and Visa payments. Lower interchange rates are conditional. American Express offers no financial incentive but can receive data for fraud prevention and reporting (lines 19–30).

## Key takeaways

From April 1, 2026, Visa supports only Level 3 and Mastercard supports both levels. Eligible cards are business, purchasing and corporate cards. Most business cards support only Level 2. The Level 2 tax minimum is 0.1%. Tax ceilings are 30% for Mastercard and 22% for Visa (lines 34–46).

For automatic or delayed automatic capture, send enhancedSchemeData.levelTwoThree in /sessions for Sessions on Checkout API v72 or later, or /payments for Advanced. For manual single or multiple partial capture, use /payments/{paymentPspReference}/captures. For Visa, reconcile discounted line totals, freight and local taxes, and send ESD at capture if totals differ (lines 56–63, 86–96, 124–126).

Both levels require customerReferenceNumber and totalTaxAmount. Level 3 requires itemDetailLines. Only Level 3 requires destination and ship-from fields when a corporate-card transaction is acquired in the US and involves shipping physical goods (lines 130–180).

Optional webhook feedback distinguishes data received from data submitted after validation. The general Level 2 fallback conflicts with Visa’s Level 3-only rule (lines 65–84, 98–120, 1633–1719).

> [!warning] Contradiction
> Conflict. On 2026-09-15, the automatic and delayed automatic capture instructions named /payments and enhancedSchemeData.levelTwoThree, but the detailed payment instructions and example used additionalData with dotted enhancedSchemeData keys. The capture table named itemDetailLines while the example used itemDetailLine under a dotted object key (lines 54–57, 116–142, 178–204, 244–277). On 2026-12-27, the guide distinguishes Sessions on Checkout API v72 or later using /sessions from Advanced using /payments for those capture settings. Manual single and multiple partial captures still use /payments/{paymentPspReference}/captures. The detailed instructions specify the same nested enhancedSchemeData.levelTwoThree fields across requests, consistent with the revised payment and capture examples (lines 56–63, 122–151, 212–248, 983–1019). This resolves the earlier request-path discrepancy in the guide without establishing that older formats stopped working.
>
> The 2026-09-15 formulas and field comparison used numbered payment lines, customerReference and modificationAmount (lines 80–90, 124–148). The 2026-12-27 guide uses itemDetailLines, customerReferenceNumber and amount.value, adds field formats and limits, and explicitly permits zero tax for Level 3 only (lines 86–96, 126–180). Both versions condition the Level 3 destination and ship-from requirements on a corporate card, US acquisition and shipment of goods. December specifies physical goods (2026-09-15 lines 135–148 and 2026-12-27 lines 152–165, 174–180).
>
> The Visa reconciliation rule and instruction to send ESD at capture when totals differ remain. Both capture examples still show a second line total of 85,000 despite a quantity of 9, unit price of 10,000 and discount of 100, which yield 89,900 (2026-09-15 lines 80–90, 267–275 and 2026-12-27 lines 86–96, 1007–1015). December repeats this discrepancy in the SDK capture examples, including Java and TypeScript (lines 1056–1064, 1583–1591).
>
> Scheme limits, validation outcomes and optional webhook configuration remain substantially unchanged (2026-09-15 lines 32–44, 59–78, 92–114, 284–370 and 2026-12-27 lines 34–46, 65–84, 98–120, 1633–1719). Both versions specify that one incorrectly formatted optional field causes Adyen to drop the optional fields and submit only required fields. Both retain Visa’s Level 3-only rule from April 1, 2026 despite generic Level 2 submission examples. Both map delayed automatic capture to CAPTURE. The separate instruction to ask Support to enable AUTHORISATION feedback when sending ESD in a payment request does not establish that AUTHORISATION replaces CAPTURE for delayed automatic capture.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] page describes sending Level 2/3 enhanced scheme data (ESD) for eligible **US Mastercard and Visa** card payments or captures. Level 2 contains purchase and tax details; Level 3 adds line-item details. The page says eligible Mastercard/Visa transactions may benefit from lower interchange rates, while American Express has no financial incentive here but may receive the data for fraud prevention and reporting. Eligibility and rate benefit are conditional, not established by the presence of fields or a sample response. [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- The guide inherits ESD eligibility and general requirements from its parent guide. Its additional limitations say that **from April 1, 2026**, Visa supports Level 3 only and Mastercard supports Levels 2 and 3; the eligible card types are business, purchasing, and corporate cards, with most business cards limited to Level 2. The Level 2 minimum total tax amount is 0.1%; the maximum is 30% for Mastercard and 22% for Visa. These are the page's dated rules, not independently verified current scheme rules. See raw lines 17–44.
- ESD goes in a payment request for automatic or delayed automatic capture, and in a capture request for manual single or multiple partial capture. The top-level flow names `enhancedSchemeData.levelTwoThree` for `/payments` and `enhancedSchemeData` for captures, but the later field instructions and examples instead put payment ESD under `additionalData.enhancedSchemeData` and capture ESD under `enhancedSchemeData.levelTwoThree`. This is a material **within-page field-path conflict**; use the applicable API/version reference before implementation. See raw lines 46–64, 116–121, and 152–280.
- Validation requires correct format and accurate data; Visa amount calculations must reconcile line totals with quantities, unit prices, discounts, freight, taxes, and capture total. The page says to send ESD in the capture request if payment and capture totals differ. Missing or malformed required fields can cause Adyen to drop all ESD; Level 3-only errors or a Level 2-only card can lead to Level 2 submission; malformed optional fields can be dropped. These are **data-submission** outcomes, not payment authorization, capture, or settlement outcomes. See raw lines 66–90.
- The field table distinguishes required Level 2/3 customer reference and tax amount, required Level 3 line-item details, and shipping/destination fields mandatory only when **all** of these hold: corporate card, US acquisition, and shipped goods. Keep the payment-versus-capture field names distinct. See raw lines 116–149.
- ESD validation feedback is optional and requires webhook configuration; AUTHORISATION feedback for automatic capture or ESD sent in the payment request additionally calls for Support enablement. The page distinguishes `enhancedSchemeDataReceived`, `enhancedSchemeDataSubmitted`, refusal reasons, and warning reasons. It maps automatic capture to AUTHORISATION and manual or delayed automatic capture to CAPTURE, but the later instruction says AUTHORISATION may apply when ESD was sent in the payment request. Feedback shows what ESD Adyen submitted to a scheme after validation; it does not prove a favorable interchange rate or a settled payment. See raw lines 48–64 and 92–114, 284–370.
- The generalized Level 3-error fallback to Level 2 and the examples mentioning submission to “Visa or Mastercard” are not reconciled with the page's **April 2026 Visa Level 3-only** rule. The webhook field table lists `null` among values, whereas the ineligible and invalid examples use empty strings; the monitoring prose uses singular `enhancedSchemeDataRefusalReason`/`enhancedSchemeDataWarningReason` while the table and examples use plural `...Reasons`. Preserve these inconsistencies rather than treating example payloads as a complete schema. See raw lines 32–39, 76–78, 105–114, 284–370.

### Detail locators · 2026-09-15

- Level 2/3 validation and Visa calculation formulas: raw lines 66–90.
- Complete payment/capture field comparison, including conditional shipping destination fields: raw lines 116–149.
- Illustrative v72 TEST requests/responses: raw lines 152–280. The payment example includes raw test card number and CVC and an `Authorised` response; it is not a safe live card-data-handling pattern or evidence of an actual payment. Both shell samples show `-X POST` without a joining backslash before `-d`, and the capture example's line-item object name differs from the field table; these examples need validation against the applicable API reference.
- Example webhook payloads for valid L3, valid L2, downgraded L3, ineligible card, and invalid ESD: raw lines 284–370. Test card numbers are at raw lines 372–379.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[adyen-payment-capture]]
- [[adyen]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/enhanced-scheme-data/l2-l3/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cards/enhanced-scheme-data/l2-l3/2026-09-15|Adyen Level 2/3 ESD snapshot]]
