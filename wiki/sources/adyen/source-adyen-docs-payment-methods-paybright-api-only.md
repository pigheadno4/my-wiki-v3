---
title: "PayBright API-only integration"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/paybright/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/paybright/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/paybright/api-only/2026-09-15.md"
tags: [adyen, paybright, api-only, redirect, canada, capture, refund]
---

## Overview

The 2026-12-27 guide covers PayBright for an existing Web API-only integration. Affirm acquired PayBright and Adyen accepts no new PayBright integrations. Merchants build the form and add PayBright in the test Customer Area. For /paymentMethods discovery in Canada, specify countryCode CA and amount.currency CAD (lines 19–45).

## Key takeaways

Collect the shopper’s full name, birth date, email, phone and billing and delivery addresses for risk checks. Send these from the server to /payments with paymentMethod.type set to paybright, countryCode, lineItems and returnUrl. shopperLocale is optional (lines 49–95).

Redirect to action.url. On return, POST the URL-decoded redirectResult in details to /payments/details and present resultCode. Without a return, await AUTHORISATION. If success is false, cancel the order and report failure. If true, report success and proceed (lines 1636–1710).

Capture defaults to automatic after authorization and charges the first installment. Capture after shipment or partial capture requires a delay or manual capture. Automatic capture enabled in Customer Area excludes partial capture, so a delay alone does not establish eligibility (lines 1714–1722).

Partial capture automatically cancels the unclaimed balance. For accounts enabled through Support for multiple partial captures, the balance after the initial capture escapes automatic cancellation. Each capture creates a separate invoice (lines 1769–1771).

Merchants may cancel uncaptured payments. Returning captured funds to the shopper requires a refund (line 1775). Check test status under Payments > Payment list (lines 1819–1821).

> [!warning] Contradiction
> Conflict in the 2026-09-15 guide between the refusal of new PayBright integrations and the instruction to request PayBright in the live Customer Area before accepting live payments (lines 17–19, 1011–1017). The 2026-12-27 guide retains the refusal and test setup but replaces the closing test and go-live section with test payment status lookup alone (lines 19–36, 1819–1827). It omits the external testing instructions and live request step. Neither omission establishes changed live eligibility or removal of a prerequisite.
>
> The 2026-09-15 guide gave one set of library examples (lines 75–826). The 2026-12-27 guide separates latest and earlier examples (lines 77–879, 881–1634). Both December curl payment examples still use test v68 and the details example uses test v72, as in September (December lines 82, 886, 1669 and September lines 78, 861). The newer Java example uses AchDetails with PAYBRIGHT where September and December’s earlier Java example use PaymentDetails (September lines 146, 193–194, 215 and December lines 150, 204–205, 226, 954, 1001–1002, 1023). This does not establish a switch to ACH or verified SDK compatibility.
>
> The redirect, missing-return webhook and capture instructions remain unchanged (2026-09-15 lines 828–914 and 2026-12-27 lines 1636–1722). The 2026-10-29 summary of the September guide understated the capture configuration requirement. Both guides require a capture delay or manual capture for capture after shipment or partial capture, while separately excluding partial capture when automatic capture is enabled in Customer Area. Neither establishes that a delay alone qualifies (September lines 906–914 and December lines 1714–1722).
>
> The 2026-10-29 summary also overstated the exception to automatic cancellation of the unclaimed balance after partial capture. Both guides limit the stated exception to the balance after the initial capture on accounts enabled for multiple partial captures. Neither promises that a balance remains available after later captures. Merchants contact Support for setup and each capture creates a new invoice (2026-09-15 lines 961–963 and 2026-12-27 lines 1769–1771).
>
> The same summary’s blanket instruction to cancel before capture and refund afterward overstated both actions. Merchants may cancel an uncaptured payment. After capture, a refund is required if the merchant wants to return funds to the shopper (2026-09-15 line 967 and 2026-12-27 line 1775).
>
> Both guides show a CAD 45 partial capture against CAD 55 in invoice lines without a discount line. Both name /payments/{paymentPspReference}/refunds in the prose but show a /refund example using originalReference (2026-09-15 lines 932–959, 971–1009 and 2026-12-27 lines 1740–1767, 1779–1817).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen|Adyen]] guide, fetched and last-modified on 2026-09-15, describes PayBright for an existing Web API-only integration: the merchant builds the payment form, collects shopper and item data, sends a server-side payment request, redirects the shopper and handles the return. It explicitly says PayBright was acquired by Affirm and Adyen will not accept new PayBright integrations. See [[source-adyen-docs-payment-methods-paybright|PayBright overview]], [[source-adyen-docs-payment-methods-affirm|Affirm]] and [[adyen-online-payments]]. The snapshot does not prove current enablement or completed payment execution.

### Key takeaways · 2026-09-15

- The guide assumes an existing API-only integration and PayBright added in the test Customer Area. Its `/paymentMethods` discovery example uses Canada, `countryCode: CA` and `amount.currency: CAD`. The merchant-built form must collect full name, date of birth, email, phone, billing and delivery addresses for PayBright risk checks, and the page calls for purchased-item `lineItems`. The server sends `/payments` with `paymentMethod.type: paybright`, shopper details, item data and `returnUrl`; `shopperLocale` is optional. The curl example targets Checkout API v68 TEST; library snippets name their own versions.
- Read the returned `action` and redirect the shopper to its `action.url`. For iOS GET presentation, the page recommends `SFSafariViewController` over WebView, and for mobile redirects strongly recommends the device default browser for compatibility and authentication handling. After return, send the URL-decoded `redirectResult` in `details` to `POST /payments/details`; use its `resultCode` for the shopper-facing outcome. The listed outcomes are Authorised, Cancelled and Refused. If the shopper does not return, await the AUTHORISATION webhook and inspect `success`. A redirect return or sample `Authorised` response is not itself evidence that any real payment occurred.
- The page says PayBright payments are automatically captured after authorization by default and that capture charges the first installment. For capture after shipment, the page suggests a capture delay or manual capture. It also mentions those options for partial capture, but separately says partial capture is unavailable when automatic capture is enabled in Customer Area. A delay alone does not establish partial-capture eligibility; the page does not reconcile these statements. Its `/capture` example uses `modificationAmount` and optional `additionalData.openinvoicedata`. An unclaimed balance after partial capture is automatically cancelled unless the account has multiple partial captures enabled through Support; each such capture creates a new invoice.
- Cancel before capture; refund after capture. For partial refund, the prose names `/payments/{paymentPspReference}/refunds` with `modificationAmount` and optional invoice data, while the example is a `/refund` shape with `originalReference`. The page does not reconcile these API forms, so use the applicable endpoint schema rather than combining their fields.
- The test section points to PayBright test details and says to request PayBright in live Customer Area before live payments. That instruction conflicts with the page's opening statement that Adyen accepts no new PayBright integrations; it cannot establish a route for new merchant onboarding.

> [!warning] Partial-capture example arithmetic
> The sample `modificationAmount` is CAD 45.00, but its invoice lines list shoes CAD 40.00 plus one pair of socks CAD 15.00, with no discount line. The documented values therefore do not reconcile within that example. Check the amount and invoice line details for the actual order before reusing its payload.

### Detail locators · 2026-09-15

- Acquisition and onboarding warning, API-only scope, risk inputs and CA/CAD discovery: pinned raw lines 15–53.
- Server `/payments` fields and TEST v68 curl example: lines 55–141; language-specific examples: 143–826. The example is a payment request, not a completed transaction.
- Redirect action, browser recommendations, `/payments/details` return and result codes: lines 828–895. No-return AUTHORISATION webhook path: lines 897–902.
- Automatic/partial capture, first-installment timing, unclaimed-balance cancellation and Support gate: lines 904–963. Cancel/refund lifecycle and endpoint/example mismatch: lines 965–1009.
- Test/live instructions and contradiction with the opening warning: lines 1011–1017.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider online integration concept
- [[source-adyen-docs-payment-methods-paybright]] — CA/CAD method overview and no-new-integration warning
- [[source-adyen-docs-payment-methods-affirm]] — separate Affirm method

## Raw Sources

- [[raw/adyen/docs/payment-methods/paybright/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/paybright/api-only/2026-09-15|PayBright API-only guide, fetched 2026-09-15]]
