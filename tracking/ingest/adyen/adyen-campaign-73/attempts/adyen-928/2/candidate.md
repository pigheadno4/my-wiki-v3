---
title: "Bank Transfer via KCP for API only"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/bank-transfer-kcp/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/bank-transfer-kcp/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/bank-transfer-kcp/api-only/2026-09-15.md"
tags: [adyen, bank-transfer, kcp, korea, api-only]
---

## Overview

The December 27, 2026 guide covers adding Bank Transfer via KCP to an existing Web API-only Advanced flow. The merchant must add the method in Customer Area and support redirect actions. The shopper selects the method on the merchant’s form, which requires no additional KCP fields (lines 17–42).

## Key takeaways

For POST /paymentMethods, specify countryCode KR and amount.currency KRW. The example response identifies the method as kcp_banktransfer (lines 46–76 and 443–454). The POST /payments example uses that paymentMethod.type. The flow asks for purchase item information, but the payment instructions say no additional parameters are needed and the example omits item fields. The requirement remains unresolved (lines 37 and 456–484).

The example response has resultCode RedirectShopper and action.type redirect. The existing integration handles the redirect. Neither that response nor the shopper’s return establishes authorization (lines 917–933).

Adding the method in the test Customer Area enables Adyen’s Payment Simulator by default. Start a payment, choose an outcome on the hosted page and wait for the shopper’s return. For Advanced flow, call /payments/details. Verify outcome handling and the payment’s appearance in the test Customer Area payment list. Simulation excludes KCP’s shopper journey. Direct KCP testing is unavailable. Authorization requires a Public Identification Certificate, and KCP supplies no bank transfer test credentials (lines 935–954).

> [!warning] Contradiction
> Conflict over purchase item information persists in both captures. On 2026-09-15 (lines 35 and 342–368) and 2026-12-27 (lines 37 and 456–484), the flow asks for item information while the payment instructions say no additional parameters are needed and the examples omit item fields. Neither capture establishes a required item schema.
>
> On 2026-09-15, lines 678–680 described the certificate requirement and absence of KCP bank transfer test credentials. They did not independently establish a broader restriction on direct testing. On 2026-12-27, lines 935–954 retain the credential limitation, explicitly rule out direct KCP testing and document Adyen-hosted simulation after setup in the test Customer Area. The earlier credential limitation does not rule out simulation. Neither capture establishes when the simulator became available.
>
> The Web API-only prerequisites, KR/KRW discovery criteria, kcp_banktransfer method type and redirect handling remain unchanged (2026-09-15 lines 23–51, 329–340 and 660–676, 2026-12-27 lines 25–53, 443–454 and 917–933).
>
> September’s SDK discovery examples include amount.value and shopperLocale. December separates latest and earlier versions for both requests. Some latest discovery examples omit both fields, while Python and Ruby show value at the top level. The curl and earlier PHP and .NET examples retain amount.value and shopperLocale. These differences establish no changed API contract or minimum Checkout API version (2026-09-15 lines 53–103, 105–178, 245–295 and 346–490, 2026-12-27 lines 55–112, 114–202, 267–315, 347–441, 460–632 and 806–915).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 snapshot describes the Bank Transfer via KCP add-on for an existing Adyen Web API-only integration, with South Korea (`KR`) and Korean won (`KRW`) in the method-discovery request. It is a method-specific supplement to the main Advanced-flow API-only guide, not a complete standalone integration. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- The merchant must have an existing API-only integration that handles `action.type: redirect` and add Bank Transfer via KCP in Customer Area. The merchant-built form includes the method but no additional method-specific fields. See raw lines 23–40.
- The `/paymentMethods` request specifies `countryCode: KR` and `amount.currency: KRW`; the example response identifies type `kcp_banktransfer`. The example uses Checkout test v72, but that example version is not a stated minimum. See raw lines 44–72 and 329–340.
- The example `/payments` request sends `paymentMethod.type: kcp_banktransfer`, amount, reference, return URL and merchant account; the example response has `RedirectShopper` and a `redirect` action. The existing integration handles that redirect. A redirect response or shopper return is not evidence of final payment authorization or settlement. See raw lines 342–368 and 660–676.
- The page's How it works step says to include additional information about items intended for purchase, but its `/payments` section says no additional parameters are needed and its sample contains no item fields. Preserve this on-page conflict; do not infer a required item schema from it. See raw lines 31–36 and 342–368.
- The Test and go live section says there are no KCP bank-transfer testing credentials because authorization requires a Public Identification Certificate, described as a digital signature for individuals. The TEST examples do not establish a runnable successful test payment, live readiness or current availability. See raw lines 678–680.

### Detail locators · 2026-09-15

- Requirements, flow and form: raw lines 23–42.
- Method discovery and request/response examples: raw lines 44–340.
- `/payments` examples, redirect response and handling: raw lines 342–676.
- Testing limitation: raw lines 678–680.

### Related · 2026-09-15

- [[adyen-online-payments]] — main online-payments concept.
- [[adyen]] — provider entry.

## Raw Sources

- [[raw/adyen/docs/payment-methods/bank-transfer-kcp/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/bank-transfer-kcp/api-only/2026-09-15|Bank Transfer via KCP for API only (2026-09-15)]]
