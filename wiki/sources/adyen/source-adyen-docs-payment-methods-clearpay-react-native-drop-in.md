---
title: "Clearpay React Native Drop-in | Adyen Docs"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/clearpay/react-native-drop-in"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/payment-methods/clearpay/react-native-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/clearpay/react-native-drop-in/2026-09-15.md"
tags: [adyen, clearpay, react-native, drop-in, redirect]
---

## Overview

The 2026-12-27 guide covers Clearpay additions to existing React Native Drop-in Sessions and Advanced integrations. Both require redirect handling and Clearpay setup in Customer Area. Sessions requires Checkout API v68 or later, although its integration prerequisite links to Advanced (lines 17–44, 879–895).

## Key takeaways

POST /sessions and POST /payments require shopper name, email, a unique shopper reference of at least three characters, country code, billing and delivery addresses and line items. Phone is optional. December adds server library examples. Both curl snippets lack a continuation after -X POST. The Advanced example returns RedirectShopper, which does not establish authorization (lines 46–780, 903–1693).

Merchant account settings determine automatic or manual capture. Partial capture requires manual capture. By default, a partial capture automatically cancels the unclaimed balance. When multiple partial captures are enabled, the unclaimed balance after the initial capture is not automatically cancelled. The guide makes no guarantee about the balance after later partial captures. Contact Support to enable multiple partial captures. If a payment remains uncaptured after 13 days, Clearpay cancels it and refunds the first installment charged at authorization. Merchants can cancel uncaptured payments and must refund captured payments to return funds (lines 790–822, 1697–1727).

Discounts require negative amounts. The £1 example applies £1 twice and omits a comma. Testing requires a Clearpay sandbox and test shopper account. Live acceptance requires a separate request in live Customer Area (lines 826–877, 1729–1780).

> [!warning] Contradiction
> On 2026-09-15, both Sessions and Advanced said Clearpay test authorizations expired in one day. Merchants using manual capture had to capture test payments within one day after authorization (lines 126–132 and 332–338). On 2026-12-27, both flows specify that test authorizations expire in 13 days and merchants using manual capture must capture test payments within 13 days after authorization (lines 792–798 and 1699–1705). Both versions allow automatic or manual capture according to merchant account configuration. The general capture deadline was 13 days in both versions. The revised test guidance establishes neither a change to the live deadline nor an operational effective date.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Docs page describes **Clearpay-specific additions** to an existing React Native Drop-in integration, separately for Sessions and Advanced server-side flows. The linked Clearpay overview identifies the UK brand and GB/GBP method matrix. This child uses GB/GBP TEST examples without proving account eligibility or a successful payment. See [[adyen-online-payments]], [[source-adyen-docs-payment-methods-clearpay]] and [[adyen]].

### Key takeaways · 2026-09-15

- Sessions calls for an existing React Native Drop-in **Sessions** flow, **Checkout API v68 or later**, redirect handling and Clearpay added in Customer Area (raw lines 25–36). Its `/sessions` table marks shopper name/email/reference (reference minimum three characters), country code, billing/delivery addresses and line items required; phone is optional (lines 40–53). The requirement row's linked “Sessions flow” base guide actually uses an **Advanced** URL at line 33, while the request and redirect links use Sessions URLs (lines 35, 42); use the matching flow rather than following that mislabeled route blindly.
- Sessions and Advanced each say no additional Clearpay-specific Drop-in configuration is needed (lines 116–120, 225–229). Their GB/GBP TEST curl examples put `-X POST` on one line and `-d` on the next without a continuation (lines 58–63 and 251–256), so the literal shell snippets are not verified copy-ready requests.
- Advanced requires an existing React Native Drop-in Advanced flow, redirect handling and Clearpay added in Customer Area (lines 213–223). Its `/payments` table marks the same shopper/country/address/item fields required, phone optional (lines 233–246); the example explicitly uses `paymentMethod.type: clearpay` (lines 248–310). The sample initial response is `RedirectShopper` with a redirect action (lines 312–326), not final authorisation or capture proof. The base integration guide owns returned-shopper and outcome handling.
- Capture can be automatic after authorisation or manual according to merchant-account configuration. Delayed capture needs delay setup or manual capture; partial capture needs manual capture. Clearpay requires capture within **13 days**, otherwise it cancels and refunds the first instalment charged during authorisation; test authorisations expire in **one day** (Sessions lines 124–132; Advanced lines 330–338). Partial manual capture cancels the unclaimed remainder unless the account is enabled for multiple partial captures, which requires Support setup and creates a new invoice per capture (lines 134–143 and 340–349).
- An uncaptured payment can be cancelled; a captured payment must be refunded to return funds. Full or partial refund requests specify `amount.value`, with `lineItems` optional (lines 145–156 and 351–360). For discounts, the text requires a negative amount, but says the example is **£1** off Item #2 while the example shows quantity **2** at **-100** minor units and lowers the total by 200; it also lacks a comma between the second item and discount object (lines 158–194 and 362–396). Treat the example as inconsistent, not copy-ready.
- Testing requires a Clearpay sandbox and test shopper account, with regional sandbox details and linked test-card references. Sandbox shows Adyen as merchant; live payments require a request in live Customer Area (lines 196–211 and 398–413). A sandbox payment-list result does not establish live enablement, successful capture, refund or settlement.

### Detail locators · 2026-09-15

- Scope, Sessions prerequisites and base-link mismatch: raw lines 15–36.
- Sessions request fields, GB/GBP TEST example, no-extra-configuration: lines 40–120.
- Sessions capture/refunds/discounts and sandbox/live: lines 122–211.
- Advanced requirements, no-extra-configuration, request table/example and redirect response: lines 213–326.
- Advanced capture/refunds/discounts and sandbox/live: lines 328–413.
- Discount prose/example mismatch and malformed JSON: lines 162–194 and 364–396.
- Linked overview UK/GB/GBP branding: `raw/adyen/docs/payment-methods/clearpay/2026-09-15.md` lines 23–31.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider online-payment architecture.
- [[source-adyen-docs-payment-methods-clearpay]] — UK product and GB/GBP matrix.

## Raw Sources

- [[raw/adyen/docs/payment-methods/clearpay/react-native-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/clearpay/react-native-drop-in/2026-09-15|2026-09-15 Clearpay React Native Drop-in Sessions and Advanced guide]]
