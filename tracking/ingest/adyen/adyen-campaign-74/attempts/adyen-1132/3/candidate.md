---
title: "FPX Online Banking Malaysia for API only"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/fpx-online-banking-malaysia/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/fpx-online-banking-malaysia/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/fpx-online-banking-malaysia/api-only/2026-09-15.md"
tags: [adyen, fpx, malaysia, online-banking, api-only]
---

## Overview

The December 27, 2026 guide adds FPX Online Banking Malaysia to an existing Web API-only Advanced integration with redirect handling. Merchants must first add FPX in Customer Area. The merchant’s form passes the shopper’s selected bank issuer ID to the server for payment (lines 17–46).

## Key takeaways

For /paymentMethods, specify countryCode MY and amount.currency MYR. The response example identifies molpay_ebanking_fpx_MY and its issuers. Include all 18 listed issuers at checkout for PayNet compliance (lines 44–69, 73–80, 470–488).

The /payments section says no additional parameters are needed, although the overview calls for item information. Examples include paymentMethod.issuer without item details. Both PHP examples use fpx_MY where curl uses molpay_ebanking_fpx_MY (lines 37, 46, 490–519, 568–591, 878–901).

The example returns resultCode RedirectShopper. The existing integration must handle action.type redirect. This response does not confirm authorization (lines 30, 38, 963–977).

Adding FPX in the test Customer Area enables Adyen’s Payment Simulator by default. It does not reproduce the FPX shopper journey. Start a payment, select an outcome, await shopper return, submit /payments/details for Advanced flow and verify outcome handling and the test payment listing (lines 981–994).

For direct tests, use an issuer ID available for the Online banking Malaysia Component in the applicable country or region. Check status in the test Customer Area under Payments > Payment list. Live acceptance requires a live Customer Area request (lines 996–1002).

> [!warning] Contradiction
> Conflict persists within both captures. On 2026-09-15 (lines 35, 44, 376–403, 465–476) and 2026-12-27 (lines 37, 46, 490–519, 588–599, 898–909), the guide calls for item information yet says no additional payment parameters are needed. Examples include the issuer without item details, and PHP uses fpx_MY where curl uses molpay_ebanking_fpx_MY. Neither capture resolves these differences. The 2026-09-15 guide described testing with an issuer ID available for the regional Online banking Malaysia Component, checking test payment status and requesting live acceptance (lines 719–725). The 2026-12-27 guide retains those direct testing and live setup instructions (lines 996–1002) and separately documents Adyen’s Payment Simulator, enabled by default when FPX is added in the test Customer Area. For Advanced flow, the merchant submits /payments/details after shopper return and checks the selected outcome and payment listing. Simulation does not reproduce the FPX shopper journey (lines 981–994). Web API-only prerequisites, MY/MYR discovery, all 18 listed issuers at checkout and the distinction between resultCode RedirectShopper and action.type redirect remain unchanged (2026-09-15 lines 27–29, 42–78, 703–717 and 2026-12-27 lines 29–31, 44–80, 963–977). December groups examples by SDK version, changes discovery field placement in some examples and revises Java and TypeScript payment enum names without establishing new API requirements (2026-09-15 lines 80–354, 425–427, 685–688 and 2026-12-27 lines 82–468, 548–550, 831–834).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 FPX Online Banking Malaysia API-only guide adds bank selection and redirect payment to an existing **Web API-only Advanced-flow** integration. It documents MY/MYR method discovery, FPX issuer IDs and a server payment request, with the base integration handling the redirect. The snapshot does not prove current bank availability, merchant eligibility or a completed transfer. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- **Prerequisites and discovery:** The page requires an existing API-only integration with `action.type: redirect` handling and FPX added in Customer Area. `/paymentMethods` discovery uses `countryCode: MY` and `amount.currency: MYR`; the example response type is `molpay_ebanking_fpx_MY` with `issuers`. Examples use Checkout v72 TEST and `shopperLocale: my-MY`, but example availability is not merchant enablement proof. [Raw lines 23–29, 71–99, 356–374]
- **Bank selection:** The merchant-built form must show the bank list; the selected bank's Issuer ID passes to the server for payment. The page says all listed issuers must be included on checkout to comply with PayNet local regulations. Its list names 18 banks and IDs; refer to raw lines 42–67 for the exact snapshot list rather than treating it as a current bank roster. [Raw lines 38–69]
- **Request conflict:** Most examples use `paymentMethod.type: molpay_ebanking_fpx_MY` plus `issuer` (for example `fpx_abb`), MYR amount, reference, return URL and merchant account. The page nevertheless says no additional `/payments` parameters are needed, and its “how it works” step mentions purchased-item information that is absent from the examples. The PHP example also sets type `fpx_MY`, unlike discovery and most other examples. Preserve these prose/example/type differences; do not infer an item schema or silently normalize the PHP type. [Raw lines 31–36, 376–403, 465–476, 545–557, 617–629]
- **Redirect and environments:** An example `/payments` response has `RedirectShopper` and `action.type: redirect`; the existing API-only flow handles the action. The testing section suggests using available issuer IDs to exercise different test results and checking Customer Area, but calls this an “Online banking Malaysia Component” despite this being an API-only page. Live acceptance requires a request in the live Customer Area. A redirect, issuer selection, shopper return, or test request is not final authorization, capture or settlement. [Raw lines 703–725]

### Detail locators · 2026-09-15

- Complete request examples and SDK-specific variants: discovery raw lines 80–354; payment raw lines 380–701. The example response includes a JavaScript-style comment inside a JSON fence, so it is illustrative rather than strict JSON. [Raw lines 356–374]
- No FPX-specific final result-code/webhook sequence, expiry, retry, tokenization, cancellation or refund route is defined here; use separately read outcome authority before asserting those behaviors.

### Related · 2026-09-15

- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/fpx-online-banking-malaysia/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/fpx-online-banking-malaysia/api-only/2026-09-15|FPX Online Banking Malaysia API only (2026-09-15)]]
