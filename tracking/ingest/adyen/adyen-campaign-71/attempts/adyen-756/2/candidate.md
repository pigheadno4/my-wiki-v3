---
title: "ACH Direct Debit account validation with giact gVERIFY"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/ach-direct-debit/verification-with-giact"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/ach-direct-debit/verification-with-giact/2026-12-27.md"
  - "adyen/docs/payment-methods/ach-direct-debit/verification-with-giact/2026-09-15.md"
tags: [adyen, ach, direct-debit, bank-verification, giact, tokenization]
---

## Overview

Adyen describes giact gVERIFY validation for ACH Direct Debit. The guide attributes first-transaction validation of consumer WEB accounts to Nacha. Giact uses a proprietary database and static rules without real-time bank access. A pass does not establish payment success (lines 19–23, 57–58).

## Key takeaways

Setup requires an online payments integration, a contract addendum, Support enablement of one account option, ACH Direct Debit in test and Standard webhook bank verification results (lines 25–38).

Both ecommerce options require the shopper’s first payment to have shopperInteraction set to ecommerce. Consumer ecommerce also requires SEC WEB. All ecommerce permits any SEC code. Adyen attempts payment after a pass and refuses it on failure (lines 44–101).

Zero-value authorization uses USD 0 and the ACH routing number. Avoid wire routing numbers. Giact does not verify checking or savings type (lines 103–144, 869–880). After a pass, /sessions uses the webhook token and /payments reuses account details. On failure, request corrections or another method (lines 502–524, 867, 1381–1401).

The /sessions webhook example prefixes the token key with tokenization. Several follow-up SDK examples omit the token. The /payments curl key contains hint markup (lines 506–517, 524–725, 896). GN01 describes negative information but passes in TEST. Read bankVerificationResult separately from raw codes (lines 1383–1384, 1416, 1432–1450).

> [!warning] Contradiction
> On 2026-09-15, the zero amount row explicitly limited the option to API-only integrations despite instructions for both /sessions and /payments (lines 44–47, 128–142, 217–228). On 2026-12-27, the row retains the same zero-value trigger regardless of shopperInteraction or SEC code and omits the API-only restriction. The guide still permits API-only integrations to select any option and recommends consumer ecommerce for Components or Drop-in (lines 38–49, 130–144, 869–880). The omission does not establish whether the restriction changed in practice. For both ecommerce options, the detailed instructions on 2026-09-15 (lines 55, 69, 81, 95) and 2026-12-27 (lines 57, 71, 83, 97) require the shopper’s first payment to have shopperInteraction set to ecommerce. Historical shorthand about the first ecommerce payment does not establish a separate payment count for ecommerce.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen guide describes **giact gVERIFY** bank-account validation for ACH Direct Debit, including account setup, three mutually exclusive trigger options, API-only/Drop-in/Components paths, zero-value checks, result codes and TEST fixtures. It concerns account validity/status before attempting a debit; it does **not** prove bank authorization, available funds, a valid shopper mandate or settled ACH payment. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- The page says Nacha requires validation of **consumer WEB** bank details on the shopper's **first transaction**. giact checks a proprietary database and static rules, **not real-time bank access**, so a pass only reduces some incorrect-routing/closed-account returns. Required setup is an Adyen contract addendum, Support enablement with one selected option, ACH Direct Debit in test Customer Area, and Standard webhook **Include Bank Verification results**. It recommends validation only on initial transaction and account changes for cost reasons. See raw lines 19–32. The broader ACH overview [[source-adyen-docs-payment-methods-ach-direct-debit]] keeps mandate/SEC/return responsibilities separate.
- Exactly **one account-configured validation option** can be selected: consumer ecommerce (first ecommerce + SEC **WEB**), all ecommerce (first ecommerce with any SEC), or zero-amount payments (`amount.value=0`, independent of interaction/SEC). The guide recommends consumer ecommerce for Drop-in/Components; its table labels zero amount **API-only**. See raw lines 34–47.
- In ordinary consumer/all-ecommerce flow, Drop-in/Components collect bank number, ACH routing number and owner name; leave `hasHolderName` and `holderNameRequired` true or collect owner name yourself. Adyen submits qualifying first-payment details to giact: passed validation proceeds to a **payment attempt**, failed validation refuses. API-only collects those fields itself and receives a refusal response. A passed account check is not payment success. See raw lines 49–99.
- **Zero amount option:** API-only form collects bank number, routing number, owner name and checking/savings type; the page warns against supplying a wire routing number and says giact does **not** verify account type. Zero-value request can store details for a later real-amount debit; outcome is in the zero-value authorization response and/or `AUTHORISATION` webhook. The guide's zero-option table says API-only, but the how-to section also has a `/sessions` tab plus a `/payments` tab; do not infer Drop-in/Components support merely from the `/sessions` example. See raw lines 101–142 and 217–286.
- The `/sessions` zero-value example uses USD 0, `storePaymentMethod: true`, `storePaymentMethodMode: enabled` or `askForConsent`, and `shopperReference`; webhook fields are described as `bankVerificationResultRaw`, `bankVerificationResult` and `storedPaymentMethodId`. Its JSON example nests the token as `tokenization.storedPaymentMethodId`, so preserve the field-name mismatch. If validation passes, the page shows a later token-based `/sessions` request for the real amount; if it fails, request corrected details or another method. See raw lines 134–215. [[adyen-tokenization]]
- The `/payments` zero-value route specifies `paymentMethod.type=ach`, bank number, checking/savings type, ACH routing number, owner name, optional billing address and USD 0. It reads Passed/Failed from response or webhook; passed details are reused for a real-amount request. Its curl example has a literal `{hint:...}paymentMethod{/hint}` key rather than clean `paymentMethod` JSON, so it should not be copied as executable code. See raw lines 217–286.
- `bankVerificationResultRaw` codes include positive, negative, format and no-data/risk categories; **do not map raw codes to Passed/Failed by name alone**. TEST fixture table shows `ND00`, `RT00`, `RT03` and even `GN01` as **Passed**, while `GS02`, `RT01`, `RT02`, `RT04` are **Failed**. The `GN01` raw description says negative information found, creating a material classification tension. TEST routing number `122105278` and mock accounts only simulate outcomes. See raw lines 288–335.

### Detail locators · 2026-09-15

- Purpose, non-real-time limit, prerequisites and webhook setting: raw lines 15–32.
- Exclusive trigger options and channel guidance: raw lines 34–47.
- Consumer/all-ecommerce collection, automatic attempt/refusal: raw lines 49–99.
- Zero-value details, account-type caveat and option scope: raw lines 101–130.
- `/sessions` zero check, webhook token and later request: raw lines 134–215.
- `/payments` zero check, malformed example key and later request: raw lines 217–286.
- Raw result descriptions and TEST Passed/Failed fixtures: raw lines 288–335.

### Related · 2026-09-15

- [[adyen-online-payments]] — ACH online-payment method route.
- [[adyen-tokenization]] — zero-value token and later payment route.
- [[source-adyen-docs-payment-methods-ach-direct-debit]] — ACH eligibility, SEC, mandate, return and refund context.

## Raw Sources

- [[raw/adyen/docs/payment-methods/ach-direct-debit/verification-with-giact/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/ach-direct-debit/verification-with-giact/2026-09-15|ACH account validation with giact, captured 2026-09-15]]
