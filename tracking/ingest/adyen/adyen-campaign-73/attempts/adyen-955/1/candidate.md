---
title: "BLIK Web Component"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/blik/web-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/blik/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/blik/web-component/2026-09-15.md"
tags: [adyen, blik, poland, web, components, online-payments, tokenization]
---

## Overview

The December 27, 2026 guide covers BLIK with a six-digit code and BLIK One Click for existing Web Components integrations from v3.9.0. Add BLIK in the test Customer Area. For One Click, contact BLIK for certification and enablement before implementation (lines 19–29).

## Key takeaways

Sessions is the default from Components v5.0.0 and needs no extra BLIK fields. For the separate /payments flow, discover BLIK with PL, PLN and a minor-unit amount. Send paymentMethod.type set to blik and the shopper’s paymentMethod.blikCode for a code payment (lines 75–79, 93–119).

For initial One Click consent, include the code, shopperReference, storePaymentMethod set to true and recurringProcessingModel set to CardOnFile. After success, save the created token with its shopper reference. At return checkout, retrieve saved accounts by shopperReference, display their labels and send the selected id as paymentMethod.storedPaymentMethodId with ContAuth and CardOnFile. Remove disabled tokens and never offer or reuse them (lines 525–548, 979–991).

For Pending, show the waiting screen during app completion. Follow AUTHORISATION success to proceed or cancel the order (lines 467–509, 935–977). Test both paths end-to-end with 999000 and follow BLIK guidelines. Add BLIK in the live Customer Area before accepting live payments. One Click also requires BLIK certification and enablement (lines 511–521, 993–1006).

> [!info] Documentation changes
> On 2026-09-15, One Click required BLIK contact for certification and enablement in the go-live instructions. On 2026-12-27, the guide also places that contact before implementation. Both retain test and live Customer Area setup and the Web Components v3.9.0 minimum (2026-09-15 lines 21–26, 469–479, 597–610 and 2026-12-27 lines 23–29, 511–521, 993–1006).
>
> On 2026-09-15, the guide described consent for future code-free payments, showed a code-bearing consent request and gave no subsequent token-charge request. It explicitly directed merchants to enable the token lifecycle webhook, listed storedPaymentMethodId and shopperReference without the data prefix and gave inconsistent BLIK.APP_LABEL and Blik.APP_LABEL spellings (lines 483–527, 574–595). On 2026-12-27, the code still belongs to the initial consent request. The revised guide distinguishes that request from later account selection and payment. It gives data.storedPaymentMethodId and data.shopperReference for token creation after initial success, retains eventId as the transaction PSP reference, uses the saved entry’s label and id, specifies ContAuth and CardOnFile for reuse and adds mandatory removal and non-use after disabling (lines 525–572, 979–991). The omitted webhook setup reminder does not establish automatic enablement.
>
> The December One Click curl example fixes September’s missing comma and adds Ecommerce. New SDK examples disagree on whether storePaymentMethod is a string or boolean (2026-09-15 lines 502–527 and 2026-12-27 lines 544–572, 606–615, 837–850, 871–885). Updated server library examples do not change the Web Components minimum. The malformed v6 constructor and Drop-in import link remain, as do the distinct Sessions and /payments instructions and the AUTHORISATION outcome rules (2026-09-15 lines 25–76, 90–116, 139–422, 425–467, 530–572 and 2026-12-27 lines 27–79, 93–119, 142–464, 467–509, 935–977).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This BLIK guide (metadata last modified 2020-10-06, captured 2026-09-15) adds BLIK to an existing **Web Components** integration. It covers BLIK with a six-digit code and a distinct BLIK One Click consent/token path. The main payment response can be `Pending` with an await-style action while the shopper completes the payment in a BLIK app; an `AUTHORISATION` webhook supplies the outcome. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- The prerequisite table says Web Components **v3.9.0 or later** and BLIK added in the **test** Customer Area. For Web Components v6 it shows a named `Blik` import and constructor; v5.x.x or earlier uses `checkout.create('blik')`. The v6 constructor sample is malformed (`const  = new Blik(...)`), and its import-guide URL is labeled Components but contains `integration=Drop-in`. The prerequisite URL also contains an encoded `/?target=_blank` fragment. Do not copy these snippets or links as verified setup instructions. See raw lines 21–66.
- The `/sessions` tab says no BLIK-specific extra fields; it calls Sessions the default with Components v5.0.0 or later. The separate `/payments` material does require BLIK fields for its API route. The page does not clearly map every version and server-side flow combination beyond those statements. See raw lines 68–92.
- For **BLIK with code**, `/paymentMethods` discovery uses `countryCode: PL`, `amount.currency: PLN` and minor-unit value. The form collects a six-digit `blikCode`; `/payments` sends `paymentMethod.type: blik` plus that code. A stored BLIK method is shown as conditional on the shopper having previously signed up for One Click. See raw lines 96–116 and 118–423.
- The shown `/payments` response has `resultCode: Pending` and an action intended for a waiting screen while the shopper completes payment in the BLIK app. The example embeds a documentation hint in `action.type` around `await`; treat the sample as annotated text, not a literal API enum. `Pending` and an app interaction are not final authorization. The guide says to use the `AUTHORISATION` webhook (`success: false` or `true`) for the outcome; `Refused` can be reported, including for an incorrect code. See raw lines 425–467.
- **BLIK One Click** describes a consent request for future payments without the six-digit code, with `shopperReference`, `storePaymentMethod: true`, and `recurringProcessingModel: CardOnFile`. The token lifecycle webhook `recurring.token.created` carries `storedPaymentMethodId`, `eventId`, and `shopperReference`; the merchant must enable that webhook. Discovery includes `shopperReference` and a linked issuer label. Yet this “without code” section repeats `paymentMethod.blikCode` as a `/payments` field, and its curl example has a missing comma after `CardOnFile` and quotes `storePaymentMethod` as a string. The prose names `additionalData.BLIK.APP_LABEL` but the example spells `Blik.APP_LABEL`. Preserve those inconsistencies; this page does not give a complete later code-free token-charge request. [[adyen-tokenization]] See raw lines 483–595.
- Testing both paths names BLIK code `999000`, guideline compliance and end-to-end testing. The with-code live step says to add BLIK in live Customer Area; the One Click live section additionally says to contact BLIK for certification and enablement before live acceptance. These are distinct statements, not proof of present account approval or a successful payment. See raw lines 78–88, 469–479 and 597–610.

### Detail locators · 2026-09-15

- Web Components version/setup and v6/v5 Component examples: raw lines 21–66.
- Sessions versus `/payments` branch: raw lines 68–92.
- BLIK-with-code PL/PLN discovery, six-digit code and request examples: raw lines 96–423.
- Pending/await waiting screen and AUTHORISATION webhook: raw lines 425–467.
- One Click discovery, consent request, token/issuer label and sample conflicts: raw lines 483–595.
- TEST codes and distinct live gates: raw lines 78–88, 469–479 and 597–610.

### Related · 2026-09-15

- [[adyen-online-payments]] — Web payment flow context.
- [[adyen-tokenization]] — shopper consent and stored-method lifecycle.
- [[source-adyen-docs-payment-methods-blik]] — BLIK method overview.

## Raw Sources

- [[raw/adyen/docs/payment-methods/blik/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/blik/web-component/2026-09-15|BLIK Web Component, captured 2026-09-15]]
