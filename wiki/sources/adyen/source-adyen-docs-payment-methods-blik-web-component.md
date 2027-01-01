---
title: "BLIK Web Component"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/blik/web-component"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/payment-methods/blik/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/blik/web-component/2026-09-15.md"
tags: [adyen, blik, poland, web, components, online-payments, tokenization]
---

## Overview

The December 27, 2026 guide covers BLIK with a six-digit code and BLIK One Click for existing Web Components integrations from v3.9.0. Add BLIK in the test Customer Area. Before implementing One Click, contact BLIK for certification and enablement (lines 19–29).

## Key takeaways

Sessions is the default from Components v5.0.0 and needs no extra BLIK fields. For BLIK with code, request /paymentMethods with PL, PLN and amount.value in minor units. Send paymentMethod.type set to blik and the shopper’s six-digit paymentMethod.blikCode to /payments (lines 75–79, 99–119).

One Click discovery specifies PL, PLN and shopperReference. Request initial consent with the code, shopperReference, storePaymentMethod set to true and recurringProcessingModel set to CardOnFile. After success, save the created token with its shopper reference. At return checkout, retrieve accounts by shopperReference, show their labels and send the selected id as paymentMethod.storedPaymentMethodId with shopperInteraction ContAuth and recurringProcessingModel CardOnFile. Remove disabled tokens and never offer or reuse them (lines 525–548, 979–991).

For Pending, show the waiting screen during app completion. On AUTHORISATION success true, proceed with the order. On false, cancel it and report failure (lines 467–509, 935–977).

Test both paths end-to-end with 999000 and follow BLIK guidelines. Add BLIK in the live Customer Area before live acceptance. One Click also requires BLIK certification and enablement (lines 511–521, 993–1006).

> [!info] Documentation changes
> On 2026-09-15, the guide directed merchants to contact BLIK for One Click certification and enablement before going live. On 2026-12-27, it also places that contact before implementation. Both captures retain the Web Components v3.9.0 minimum, test Customer Area setup, test code 999000 and live Customer Area setup before acceptance (2026-09-15 lines 21–26, 469–479, 597–610 and 2026-12-27 lines 23–29, 511–521, 993–1006).
>
> On 2026-09-15, One Click covered consent for future code-free payments and showed a code-bearing enrollment request without specifying a subsequent token-charge request. The guide explicitly instructed merchants to enable the token lifecycle webhook, listed storedPaymentMethodId and shopperReference without the data prefix and gave inconsistent BLIK.APP_LABEL and Blik.APP_LABEL spellings (lines 483–527, 574–595). On 2026-12-27, the initial consent request still includes the code. After initial success, the guide identifies data.storedPaymentMethodId and data.shopperReference in recurring.token.created and retains eventId as the transaction PSP reference. Returning shoppers select a labeled stored account. Its id supplies paymentMethod.storedPaymentMethodId for a subsequent ContAuth and CardOnFile payment. The guide adds removal and non-use of tokens disabled after issuer-app removal or expiry (lines 525–572, 979–991). The omitted webhook setup reminder does not establish automatic enablement.
>
> The single September One Click curl example quoted true for storePaymentMethod and lacked a comma after CardOnFile. December fixes the comma, retains the quoted value and adds shopperInteraction Ecommerce. The newly supplied SDK examples use both strings and booleans for storePaymentMethod (2026-09-15 lines 502–527 and 2026-12-27 lines 544–572, 606–615, 763–773, 837–850, 871–885).
>
> December updates several server library examples without changing the Web Components minimum. Both captures retain the malformed v6 constructor, the import link pointing to Drop-in, distinct Sessions and /payments instructions, branch-specific discovery fields and AUTHORISATION outcome rules (2026-09-15 lines 25–76, 96–116, 139–422, 425–467, 483–500, 530–572 and 2026-12-27 lines 27–79, 99–119, 142–464, 467–509, 525–542, 935–977).

## Related

- [[adyen]] · [[adyen-online-payments]] · [[adyen-tokenization]]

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
