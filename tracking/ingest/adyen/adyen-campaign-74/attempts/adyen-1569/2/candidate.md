---
title: "Pix API-only integration"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/pix/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/pix/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/pix/api-only/2026-09-15.md"
tags: [adyen, pix, api-only, qr-code, brazil, asynchronous-payments]
---

## Overview

The December 27, 2026 guide covers adding Pix to an existing Web API-only Advanced integration. Add Pix in Customer Area, support the qrCode action and request available methods with countryCode BR and amount.currency BRL. The shopper selects Pix and uses the displayed QR code to complete payment (lines 17–39, 54–61).

## Key takeaways

Collect the shopper’s first and last name and CPF or CNPJ, pass them to the server for /payments and display them beside the QR code. The form says to submit both, although the request table marks only paymentMethod and amount as required and the following text recommends both identity fields (lines 41–50, 464–479).

The Pix payment expiration, sessionValidity, has a one-year maximum. It defaults to one hour through Checkout API v71 and 24 hours from v72 (line 475).

Pending with qrCodeData does not confirm payment. The Pending response and successful AUTHORISATION test webhook have different PSP references. The request shows BRL amount.value 10000 and the webhook shows 100000. These examples establish no overpayment rule (lines 493–523, 1186–1235).

Refund through Customer Area or the Refund API within 90 days after payment. Promote pending offers to sales only for test simulation and reconciliation. Request Pix in live Customer Area before accepting live payments (lines 1287–1304).

> [!info] Documentation changes
> On 2026-09-15, line 361 gave Pix payment expiration defaults without stating a maximum. On 2026-12-27, line 475 adds a one-year ceiling for sessionValidity while retaining one hour for Checkout API v71 or earlier and 24 hours for v72 or later. September’s silence does not establish that longer periods were allowed or when enforcement began.
>
> December groups SDK examples by version. September’s Python and Ruby /paymentMethods examples put value inside amount. December’s latest Python and Ruby examples place value at the top level, while curl retains amount.value. The BR/BRL instructions remain unchanged, and the examples establish no API contract change (2026-09-15 lines 52–79, 253–303, 367–407 and 2026-12-27 lines 54–84, 275–323, 355–374, 481–523, 1006–1046).
>
> Both captures instruct merchants to submit the shopper’s name and CPF or CNPJ in the form section but recommend sending them in the request section (2026-09-15 lines 39–48, 354–365 and 2026-12-27 lines 41–50, 468–479). The 2026-10-30 summary attributed the unavailability of separate, partial and multiple partial captures to a different guide. These API-only captures say to capture the payment but establish neither a procedure nor eligibility for those variants (2026-09-15 lines 31–37, 350–365 and 2026-12-27 lines 33–39, 464–479).
>
> The 2026-10-30 summary called the example amounts minor units. Neither capture specifies their denomination. Both show BRL amount.value 10000 in the request and 100000 in the test webhook. The request supplies a merchant reference and no PSP reference. The Pending response and webhook have different PSP references, so the examples cannot establish an overpayment rule (2026-09-15 lines 377–407, 857–873, 879–906 and 2026-12-27 lines 493–523, 1186–1202, 1208–1235). The 90-day refund window, test simulation and live request prerequisite remain unchanged (2026-09-15 lines 958–975 and 2026-12-27 lines 1287–1304).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured Adyen guide describes **Pix additions to an existing API-only online payment integration**: obtaining availability for BR/BRL, collecting shopper identity data, submitting a Pix payment, presenting its QR-code action, and following asynchronous payment status. It also documents payment expiration, refunds, and test/live setup. See [[adyen]], [[adyen-online-payments]], and the method-level [[source-adyen-docs-payment-methods-pix]] for the Brazil-local-entity and capability context. A request example or QR display is not proof of payment.

### Key takeaways · 2026-09-15

- **Prerequisites and availability:** the page assumes an existing API-only Advanced-flow integration that handles the additional `action.type: qrCode`, and Pix added in Customer Area (raw lines 23–29). To request Pix in `/paymentMethods`, specify `countryCode: BR` and `amount.currency: BRL` (raw lines 52–59). The returned `type: pix` example is an example of availability, not a guarantee for every account (raw lines 337–348).
- **Shopper data and request fields:** the form section says to collect first/last name and CPF or CNPJ, pass both to the server, and show them beside the QR code for identification (raw lines 39–48). The later `/payments` table marks `paymentMethod` and `amount` with required checkmarks, leaves `shopperName` and `socialSecurityNumber` unmarked, then advises sending both for shopper identification (raw lines 350–365). Preserve this tension: do not reclassify the unmarked table fields as universally mandatory or omit the form prose. The same table lists optional `shopperStatement` (under 60 characters if supplied), `sessionValidity`, and line-item fields; use the raw table for exact descriptions/limits.
- **Payment expiration:** `sessionValidity` is described as the Pix **payment** expiration date; its stated default is **1 hour for Checkout API v71 or earlier** or **24 hours for v72 or later** (raw line 361). The response example includes `additionalData.pix.expirationDate`, but the captured guide does not establish a separate QR display/countdown expiry rule (raw lines 853–873). The request examples use a fixed 2025 date and are illustrative, not a current expiration value (for example raw lines 371–407).
- **Asynchronous result and amount caveat:** the example `/payments` response is `resultCode: Pending` with a `qrCode` action, `qrCodeData` and a payment expiration timestamp (raw lines 853–873). A separate test webhook example shows `AUTHORISATION` and `success: true` (raw lines 875–940). Its amount and `pix.originalAmountValue` are **100000 BRL minor units**, whereas the illustrated `/payments` request amount is **10000** (raw lines 377–380, 885–900); the source supplies no reconciliation explanation or overpayment rule connecting those examples. Do not treat Pending/QR issuance as paid, infer an overpayment feature from the mismatch, or use an example success webhook as live proof.
- **Refund and test/live boundaries:** the guide says refunds are available within **90 days after payment** through Customer Area or Refund API (raw lines 958–960). It calls Pix asynchronous and describes test-only promotion of a pending offer to sale, test reconciliation, paid offers in Payment list, and a request in **live Customer Area** before accepting live Pix (raw lines 962–975). Test promotion is not a production settlement operation.
- **Capture wording caveat:** the high-level `How it works` list says “capture the payment” (raw lines 31–37), while the method overview matrix marks **separate, partial and multiple partial captures** unavailable. The API-only page gives no distinct Pix capture endpoint recipe; do not infer support for those capture variants from this generic step.

### Detail locators · 2026-09-15

- Existing API-only, QR-action and Customer Area prerequisites: raw `## Requirements`, lines 23–29.
- Form identity collection and BR/BRL availability request: raw lines 39–59; multi-language `/paymentMethods` examples and response: raw lines 61–348.
- `/payments` field requiredness, optional descriptions and versioned payment-expiration defaults: raw lines 350–365; multi-language examples: raw lines 367–851.
- Pending QR action, expiration field and separate success webhook example: raw lines 853–940; optional payer-info notification settings: raw lines 944–956.
- Refund window and asynchronous test/live instructions: raw lines 958–975.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-pix]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/pix/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/pix/api-only/2026-09-15|Pix API-only guide, captured 2026-09-15]]
