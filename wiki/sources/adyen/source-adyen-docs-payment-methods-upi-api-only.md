---
title: "UPI API-only payments"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/upi/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/upi/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/upi/api-only/2026-09-15.md"
tags: [adyen, upi, india, api-only, redirects, qr]
---

## Overview

The December 27, 2026 guide covers UPI payments in India through a merchant-built API-only Advanced Web checkout. Build the integration and add UPI in the test Customer Area before starting (lines 19–28). Adyen recommends Intent for mobile shoppers and QR for desktop or tablet shoppers (lines 32, 148).

## Key takeaways

Send INR amounts in minor units to `/payments`. For `upi_intent`, specify `paymentMethod.appId` and redirect the shopper using `action.url`. For `upi_qr`, render `action.qrCodeData` at checkout (lines 36–57, 95–107, 152–156, 183–185, 211–217).

Adyen says it will no longer offer Collect for new merchant integrations. It strongly recommends that merchants using Collect through a custom Checkout API and UI migrate to Intent or QR. For `upi_collect`, send the shopper’s `paymentMethod.virtualPaymentAddress` and await the webhook (lines 258–265, 334–339, 363–365).

Optional Collect ID validation is available only on Adyen Direct. Proceed on `valid`, technical `unknown` or technical validation failures including HTTP 4xx/5xx. Block only explicit `invalid`. Validation cannot guarantee a debit (lines 267–285, 318–330).

For all three paths, `Pending` leaves the outcome open. The recommended five-minute countdown is a reminder. On `AUTHORISATION`, inform the shopper and proceed with the order if `success` is true or cancel it if false (lines 99–122, 215–234, 379–400).

> [!warning] Contradiction
> Conflict resolved. On 2026-09-15, all three simulator checklists specified `AUTHORISED` (lines 136, 248, 414), while the payment outcome tables specified `AUTHORISATION` (lines 114–117, 218–221, 384–387). On 2026-12-27, the checklists specify `AUTHORISATION` (lines 141, 253, 419), matching the unchanged outcome tables (lines 119–122, 223–226, 389–392). September described Adyen redirecting the tester for Intent (lines 127–128, 239–240, 405–406). December directs the integration to redirect the shopper to the hosted simulator, while web QR still requires scanning the code (lines 132–133, 244–245, 410–411). The revised test instructions do not establish a live webhook change. The earlier summary incorrectly described November 2025 as the Collect cutoff. Both captures date NPCI’s notice of planned deprecation to that month. Adyen says it will no longer offer Collect for new merchant integrations and strongly recommends migration to Intent or QR for merchants already using Collect through a custom Checkout API and UI. Neither capture establishes an effective cutoff date or termination of existing Collect payments (2026-09-15 lines 255–258, 2026-12-27 lines 260–263).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2022-modified, 2026-09-15-captured [[adyen]] **India UPI API-only** guide describes a merchant-built checkout form and three one-off paths: UPI **Intent** app redirect, **QR** scan and legacy **Collect** UPI ID/VPA. It routes through [[adyen-online-payments]]. The body also contains a November 2025 UPI Collect change, so the old metadata date is not a reliable freshness marker. A `Pending` request result, app launch, QR display or VPA validation is not final payment evidence.

### Key takeaways · 2026-09-15

- The stated prerequisite is an existing **API-only Advanced Web** integration and adding the payment method in **test Customer Area**. The examples use INR in minor units and TEST Checkout URLs, with **v72** for Intent, **v68** for QR and Collect, and a **v71** validation example. These are example endpoint versions, not a common minimum version or proof of current live eligibility.
- **UPI Intent:** the `/payments` request specifies `paymentMethod.type: upi_intent`, an `appId` for the chosen third-party UPI app, and INR amount. The page lists app IDs including gpay, phonepe, bhim, paytm, amazonpay and others at the raw locator. It recommends Intent for mobile shoppers and screen-size detection; the response's `Pending` and `action.url` direct a mobile app switch. Android may offer compatible apps; iOS chooses a default. The recommended iOS/Android browser containers for GET redirects are advice, not a guarantee of safe return or successful debit.
- **UPI QR:** the `/payments` request uses `paymentMethod.type: upi_qr` and INR amount. `action.qrCodeData` is rendered at checkout for a shopper to scan in a UPI app; the page recommends QR for desktop/tablet and a five-minute **reminder timer**, without asserting a five-minute transaction expiry. The illustrative response shows `Pending`, `qrCode`, `details` and `redirect` data; its fields are example output, not a complete universal contract.
- **UPI Collect:** the page says NPCI informed partners in **November 2025** of planned Collect deprecation, and Adyen would stop offering Collect to **new merchant integrations** while strongly recommending that existing custom Checkout API/UI Collect merchants migrate toward Intent/QR. It does not say existing Collect transactions had already ended. Collect requests use `paymentMethod.type: upi_collect`, shopper-entered `virtualPaymentAddress` and INR; `action.type: await` means to await the webhook.
- Optional `/validateShopperId` can check Collect VPA format/current recognition only on **Adyen Direct**, not legacy Billdesk/PayU. It does **not guarantee a later debit**. The table allows `valid` or technical `unknown` to proceed and blocks explicit `invalid`; the prose says HTTP 4xx/5xx validation failures should also proceed rather than block. A successful VPA check is not authorization.
- Intent, QR and Collect instruct the merchant to use **AUTHORISATION** webhook success/failure for payment outcome after shopper action; `Pending` means the final status is unavailable. A recommended five-minute waiting/countdown screen and subsequent shopper redirect/presentation depend on that asynchronous result. The repeated TEST simulator checklist instead spells the eventCode **AUTHORISED**, conflicting with the guide's **AUTHORISATION** webhook tables; retain this mismatch rather than treating either spelling as established from the test example. Simulator selections, Customer Area listing and recommended modification tests are instructions, not observed outcomes.

### Detail locators · 2026-09-15

- [[raw/adyen/docs/payment-methods/upi/api-only/2026-09-15|Pinned raw]], lines 14–23: API-only/India scope and prerequisite; lines 25–99: Intent fields, app list, TEST v72 example, Pending/action URL and app redirect.
- Same raw, lines 101–139: recommended browser/waiting UI, AUTHORISATION webhook and TEST simulator checklist with differing `AUTHORISED` spelling.
- Same raw, lines 141–251: QR fields, TEST v68 example, QR render/wait, webhook status and repeated simulator checklist.
- Same raw, lines 253–325: dated Collect change, optional VPA validation, Adyen Direct/legacy split and invalid versus technical-error handling.
- Same raw, lines 327–425: Collect TEST v68 example, await/webhook outcome and repeated simulator guidance; code samples include placeholders and should not be treated as a production implementation.

### Related · 2026-09-15

- [[adyen-tokenization]] — separate token lifecycle context; this page concerns the UPI one-off flows, not AutoPay mandates.

## Raw Sources

- [[raw/adyen/docs/payment-methods/upi/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/upi/api-only/2026-09-15|UPI API only]]
