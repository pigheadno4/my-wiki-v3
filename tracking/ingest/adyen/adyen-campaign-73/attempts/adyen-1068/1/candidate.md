---
title: "DANA for API only"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/dana/api-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/dana/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/dana/api-only/2026-09-15.md"
tags: [adyen, dana, api-only, wallets, indonesia]
---

## Overview

The December 27, 2026 guide covers DANA in an existing Web API-only Advanced integration. Add DANA in Customer Area, list it on the merchant-built form and handle redirect actions. The form needs no shopper information. Ordinary /payments requests need no extra DANA parameters. The overview mentions item information only where applicable (lines 25–42, 360–364).

## Key takeaways

DANA is absent below 300 IDR. The /paymentMethods table specifies IN/INR, while the examples use ID/IDR. The guide leaves discovery inputs unresolved (lines 46–75, 101–107, 364).

For recurring payments, send storePaymentMethod set to true and a unique shopperReference. Configure the server to receive recurring.token.created after settlement. For later /payments requests, supply paymentMethod.storedPaymentMethodId, the same shopperReference, shopperInteraction set to ContAuth and recurringProcessingModel set to Subscription for fixed intervals or UnscheduledCardOnFile for non-fixed intervals (lines 373–401). Some revised SDK examples use conflicting ACH details (lines 451–464, 557–569, 647–657, 752–762).

Adding DANA in the test Customer Area enables Adyen’s simulator by default. It omits DANA’s shopper journey. Direct successful live-payment testing requires a real DANA-registered mobile number. Request DANA in the live Customer Area before accepting live payments (lines 887–912).

> [!warning] Contradiction
> Conflict persists in discovery. On 2026-09-15 the /paymentMethods table specified IN/INR while the example used ID/IDR (lines 44–71). On 2026-12-27 the table and examples still disagree (lines 46–75, 101–107). The new Python and Ruby discovery examples place value outside amount, unlike the table and curl request (lines 54, 69–73, 279–286, 304–311). These examples cannot establish the correct request shape or merchant eligibility.
>
> The 2026-09-15 recurring Java and C# examples used DANA and IDR (lines 166–174, 219–233). On 2026-12-27 the revised Java example selects ACH and uses the currency placeholder String, while C# contains an incomplete ACH type expression (lines 451–464, 551–569). Go and TypeScript use ACH models with the value dana (lines 647–657, 752–762). The curl examples still use dana and IDR (lines 408–425, 777–794). The documented settlement trigger and subsequent token fields remain unchanged (2026-09-15 lines 100–128, 2026-12-27 lines 373–401).
>
> On 2026-09-15 the testing section described a real registered number for successful live payments and gave no simulator procedure (lines 329–337). On 2026-12-27 the guide explicitly separates Adyen simulation from direct DANA testing (lines 887–912). The real-number condition applies to direct successful live-payment tests. The live Customer Area request remains necessary. The existing redirect setup and 300 IDR minimum also remain unchanged (2026-09-15 lines 23–40, 87–91, 2026-12-27 lines 25–42, 360–364).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 DANA API-only page adds DANA to an existing Web API-only Advanced-flow integration. It covers method discovery, a merchant-built payment form, redirect handling, a separate recurring-token route, and test/live setup. It is a historical snapshot, not proof of current availability, merchant eligibility, or payment execution. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- **Base flow:** Requires the existing API-only integration, handling `action.type: redirect`, and adding DANA in Customer Area. The shopper chooses DANA; the merchant-built form need not collect extra shopper information for this method. The existing integration handles the redirect. The page says no extra ordinary `/payments` parameters are needed, while its “how it works” step mentions additional item information *if applicable* without specifying a field here; do not infer an unconditional item requirement. [Raw lines 23–42, 87–89]
- **Discovery conflict:** The `/paymentMethods` parameter table says `countryCode: IN` and `amount.currency: INR`, but the immediately following example request uses `countryCode: ID`, `currency: IDR`, and locale `id-ID`. The page also gives a **300 IDR** minimum below which DANA does not appear. Preserve this table/example mismatch; this page alone cannot establish the correct country/currency discovery values or eligibility for a merchant. The example uses Checkout v72 TEST and an idempotency-key placeholder; it is illustrative, not a validated live request. [Raw lines 44–91]

> [!warning] Contradiction
> The `/paymentMethods` parameter table on this page says **IN/INR** (its raw lines 50–51), whereas its example says **ID/IDR** (lines 65–70) and the [[source-adyen-docs-payment-methods-dana|DANA overview]] matrix also says **ID/IDR** (overview raw line 39). The overview's 300-IDR minimum (line 41) does not settle which discovery inputs are required. These 2026-09-15 snapshots leave actual discovery behavior and merchant eligibility unresolved; the example is not proof of an operational or currently supported request.
- **Recurring:** The separately described token request includes `storePaymentMethod: true` and `shopperReference`. Once the initial payment has settled, a `recurring.token.created` webhook supplies `storedPaymentMethodId`; the merchant server needs the recurring-token lifecycle webhook. Later `/payments` use the stored ID, the shopper reference, `shopperInteraction: ContAuth`, and `recurringProcessingModel: Subscription` for fixed intervals or `UnscheduledCardOnFile` for non-fixed intervals. A request, redirect or example response does not prove token creation or settlement. [Raw lines 93–128]
- **Test/live:** The page says successful DANA live payments need a real mobile number registered with DANA, points to Customer Area for test-payment status, and requires a DANA request in live Customer Area before live acceptance. Its phrase “test successful DANA live payments” mixes environment terms; do not infer a TEST simulator. [Raw lines 329–337]

### Detail locators · 2026-09-15

- Discovery request/response examples: raw lines 44–85. The response shows method `type: dana`; no observed availability is implied.
- Recurring `/payments` examples in curl and language SDKs use IDR and TEST settings: raw lines 130–327. They do not resolve the discovery table's IN/INR contradiction.
- Final authorization, capture, settlement, failure and refund outcomes need separate payment-status or base-guide evidence.

### Related · 2026-09-15

- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/dana/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/dana/api-only/2026-09-15|DANA for API only (2026-09-15)]]
