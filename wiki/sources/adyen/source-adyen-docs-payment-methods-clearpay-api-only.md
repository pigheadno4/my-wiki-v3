---
title: "Clearpay API-only integration | Adyen Docs"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/clearpay/api-only"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/payment-methods/clearpay/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/clearpay/api-only/2026-09-15.md"
tags: [adyen, clearpay, api-only, redirect, checkout]
---

## Overview

The 2026-12-27 Clearpay API-only guide assumes an existing Advanced-flow integration with redirect handling and Clearpay added in Customer Area. The merchant builds a form collecting the shopper’s full name, email and billing and delivery addresses for risk checks (lines 17–50).

## Key takeaways

Use GB and GBP for POST /paymentMethods. POST /payments requires shopper details, a unique shopper reference of at least three characters, country, both addresses and line items. December adds language-specific library examples alongside v72 test curl requests. RedirectShopper signals a redirect, leaving authorisation and capture unconfirmed (lines 54–379, 381–1160).

Merchant settings determine automatic or manual capture. Test authorisations expire in 13 days. Manual test capture must occur within that window. Missing the general 13-day deadline triggers cancellation and a refund of the first instalment. Partial capture requires manual capture. By default, a partial capture automatically cancels the unclaimed balance. When multiple partial captures are enabled, the unclaimed balance after the initial capture is not automatically cancelled. The guide makes no guarantee about the balance after later partial captures (lines 1162–1181).

Cancel uncaptured payments and refund captured funds. The discount example applies two £1 reductions and omits a comma between objects (lines 1183–1228). Testing requires a Clearpay sandbox and test shopper account. Live acceptance requires a separate request in live Customer Area (lines 1230–1245).

> [!warning] Contradiction
> On 2026-09-15, line 196 gave Clearpay test authorisations a one-day expiry and required manual test capture within one day after authorisation. On 2026-12-27, line 1170 gives both test windows as 13 days. The general capture deadline remained 13 days after authorisation in both captures (2026-09-15, lines 190–194 and 2026-12-27, lines 1164–1168). The change in test guidance establishes neither an effective date nor a change to live payment handling.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Docs page adds **Clearpay** to an existing API-only integration: the merchant builds the payment form, discovers the method, makes a server-side payment request and handles a redirect through the linked base guide. The related Clearpay overview identifies the UK brand and GB/GBP matrix. See [[adyen-online-payments]], [[source-adyen-docs-payment-methods-clearpay]] and [[adyen]].

### Key takeaways · 2026-09-15

- The prerequisite is an existing API-only Advanced-flow integration with redirect handling and Clearpay added in Customer Area (raw lines 23–29). The merchant-built form must collect full name, email, billing address and delivery address for Clearpay risk checks (lines 31–50). This is separate from the page's server request table.
- For `/paymentMethods` discovery, the guide says to use `countryCode: GB` and `amount.currency: GBP` to include Clearpay in the response (lines 52–60). Its v72 TEST response example shows `type: clearpay` (lines 61–91); that response is an example, not proof the method will be enabled for a given merchant. The example curl has `-X POST` on one line and `-d` on the next without a continuation (lines 64–69).
- The `/payments` table marks shopper name/email/reference (reference minimum three characters), country code, billing/delivery addresses and line items required; phone is optional (lines 93–106). The v72 TEST example sets `paymentMethod.type: clearpay` (lines 108–170) and has the same `-X POST`/missing-continuation issue (lines 111–116). Its initial response is `RedirectShopper` with a redirect action (lines 172–186), not final authorisation or capture proof. Use the linked base integration for return handling and outcome.
- Capture may be automatic after authorisation or manual, depending on merchant-account configuration. Delay requires delay setup or manual capture; partial capture requires manual capture. Clearpay requires capture within **13 days** after authorisation; otherwise it cancels and refunds the first instalment charged during authorisation. Test authorisations expire in **one day** (lines 188–196). A partial manual capture cancels the unclaimed remainder unless **multiple partial captures** are enabled by Support, which creates a new invoice per capture (lines 198–207).
- An uncaptured payment can be cancelled; captured funds are returned through refund. Full or partial refund requests specify `amount.value`, with `lineItems` optional (lines 209–218). The discount prose says a negative amount is required and describes **£1** off Item #2. The example uses quantity **2** at **-100** minor units, lowering the order total from 1000 to 800; this arithmetic is consistent with £1 off **each** of two Item #2 units, while the prose does not settle per-unit versus total intent. The illustrative JSON also omits a comma between the second item and discount object (lines 220–254), so do not copy it unchanged.
- Testing needs a Clearpay sandbox and shopper account, with regional sandbox details and linked test-card references. In sandbox the merchant display name is Adyen; live acceptance requires submitting a Clearpay request in live Customer Area (lines 256–271). Test status does not establish live enablement, capture, refund or settlement.

### Detail locators · 2026-09-15

- Scope, prerequisites, form and shopper details: raw lines 15–50.
- GB/GBP method discovery and v72 TEST example: lines 52–91.
- Payment request table, v72 TEST example and redirect response: lines 93–186.
- Capture expiry, partial capture, refunds/cancellations: lines 188–218.
- Discount per-unit/total ambiguity and illustrative JSON syntax: lines 220–254.
- Sandbox/live setup and base API-only route: lines 256–275.
- Linked overview UK/GB/GBP branding: `raw/adyen/docs/payment-methods/clearpay/2026-09-15.md` lines 23–31.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider online-payment architecture.
- [[source-adyen-docs-payment-methods-clearpay]] — UK product and GB/GBP matrix.

## Raw Sources

- [[raw/adyen/docs/payment-methods/clearpay/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/clearpay/api-only/2026-09-15|2026-09-15 Clearpay API-only redirect and lifecycle guide]]
