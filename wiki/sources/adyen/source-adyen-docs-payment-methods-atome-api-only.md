---
title: "Adyen Atome API-only integration"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/atome/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/atome/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/atome/api-only/2026-09-15.md"
tags: [adyen, atome, api-only, advanced-flow, malaysia, singapore, redirect]
---

## Overview

The December 27 guide adds Atome to an existing Web API-only Advanced flow. Add Atome in Customer Area and configure redirect handling. The shopper selects Atome and enters details in the merchant-built form. The merchant sends purchase details and Atome starts the shopper’s repayment period (lines 17–38).

## Key takeaways

Collect the shopper’s full name, email, phone and billing and delivery addresses for risk checks. For `/paymentMethods` discovery and `/payments`, pair MY with MYR or SG with SGD. The `/payments` table requires `paymentMethod.type` set to `atome`, `shopperName`, `shopperEmail`, `telephoneNumber`, `billingAddress`, `lineItems` and `countryCode`. The merchant may omit `deliveryAddress` when it matches `billingAddress` (lines 40–68, 471–484).

`RedirectShopper` calls for a redirect and does not confirm payment success. For a partial refund, specify the refund `amount` in `/payments/{paymentPspReference}/refunds` (lines 1501–1523).

Adding Atome in the test Customer Area enables Adyen’s simulator by default. Select an outcome, wait for the shopper’s return, submit `/payments/details` for the Advanced flow, then verify outcome handling and the test Payment list. The simulator omits Atome’s app and website journey. Direct testing requires a separate Atome sandbox shopper account per location from your Adyen contact. For live acceptance, contact Adyen Support to add Atome in the live Customer Area (lines 1525–1560).

> [!warning] Contradiction
> Conflict in testing scope. On 2026-09-15, lines 1111–1129 presented an Atome sandbox shopper account as necessary for testing generally. On 2026-12-27, lines 1525–1544 distinguish two routes. Only direct Atome testing carries that account requirement. Adding Atome in the test Customer Area enables Adyen’s simulator by default. It tests selected redirect outcomes without recreating the Atome app or website journey. After the shopper returns, the Advanced flow calls for `/payments/details` and verification of both outcome handling and the test Payment list. Separate direct-test accounts per location, QR test apps and Support-assisted live setup remain in place (2026-09-15 lines 1113–1129, 2026-12-27 lines 1544–1560).
>
> The Web API-only Advanced flow prerequisites, MY/MYR and SG/SGD pairs, shopper and item data, matching-address exception for `deliveryAddress`, redirect and partial refund instructions remain unchanged (2026-09-15 lines 15–66, 357–370, 1087–1109, 2026-12-27 lines 17–68, 471–484, 1501–1523).
>
> December separates latest and earlier SDK examples for discovery and payment (2026-09-15 lines 68–342, 372–1085, 2026-12-27 lines 70–456, 486–1499). September’s Python and Ruby discovery examples nested `value` under `amount`. December’s latest Python and Ruby discovery examples put `value` at the top level, several other SDK examples omit it, and both December v72 curl discovery examples retain `amount.value` (2026-09-15 lines 73–86, 260–309, 2026-12-27 lines 72–126, 219–381). These differences do not establish a changed API contract. The curl examples still lack a shell continuation between `-X POST` and `-d` (2026-09-15 lines 77–78, 381–382, 2026-12-27 lines 81–82, 371–372, 497–498, 1253–1254).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen|Adyen]] page, fetched and marked last modified 2026-09-15, adds Atome to an existing **Web API-only Advanced-flow** integration. The merchant builds the payment form, makes Checkout API discovery/payment requests, and handles the redirect action through its base integration. See [[adyen-online-payments]] and the separate [[source-adyen-docs-payment-methods-atome|Atome overview]] for method-level product limits. This captured guide is not evidence of current merchant eligibility or payment success.

### Key takeaways · 2026-09-15

- **Prerequisites and form:** Start with an existing API-only integration configured for additional `action.type: redirect` handling, then add Atome in Customer Area. The merchant-built form collects the shopper's full name, email, phone, billing and delivery addresses for Atome risk checks and includes purchase-item details in the payment request. For method discovery, use supported country/currency pairs **MY/MYR** and **SG/SGD**; `/paymentMethods` examples show `type: atome` when available. A sample response does not guarantee account availability.
- **Payment request:** The `/payments` table marks `paymentMethod.type: atome`, name, email, phone, billing address, line items, and country code required. It describes delivery address as optional when billing and delivery addresses are the same. The TEST v72 sample uses SG/SGD and an HTTPS `returnUrl`. The response has `resultCode: RedirectShopper` and `action.type: redirect`; the shopper must be redirected and return handling completed under the base flow. This is a redirect instruction, not a settled payment.
- **Refund and test/live:** For a partial refund, the page calls for the refunded `amount` in `/payments/{paymentPspReference}/refunds`. Its refunds/cancellations heading supplies no additional method-specific cancellation instructions. Testing requires an Atome sandbox shopper account from the Adyen contact, with a different account for each country/region tested; QR test apps and test Customer Area status are linked. Live acceptance requires contacting Adyen Support to add Atome in the **live** Customer Area.
- **Sample and method boundaries:** The TEST curl examples for both `/paymentMethods` and `/payments` omit a shell continuation between `-X POST` and `-d`, so they are not copy-ready. The discovery sample's `shopperLocale: sg-SG` is an example value, not a required locale rule. The separate captured overview excludes portable electronics and says Atome payments capture automatically after authorization; this API-only add-on does not repeat those product/capture qualifications.

### Detail locators · 2026-09-15

- Purpose, existing API-only and redirect prerequisites: pinned raw lines 15–29. Merchant-built form, risk-check data and country/currency pairs: lines 31–57. `/paymentMethods` filters, v72 TEST examples and response: lines 59–355.
- `/payments` required/optional table and SG/SGD v72 TEST example: lines 357–1085. Redirect response: lines 1087–1101. Partial refund and test/live steps: lines 1103–1133. Method-level product/capture limits reside in [[source-adyen-docs-payment-methods-atome]].

### Related · 2026-09-15

- [[adyen-online-payments]] — provider integration concept
- [[source-adyen-docs-payment-methods-atome]] — method overview and product restrictions

## Raw Sources

- [[raw/adyen/docs/payment-methods/atome/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/atome/api-only/2026-09-15|Atome API-only guide, fetched 2026-09-15]]
