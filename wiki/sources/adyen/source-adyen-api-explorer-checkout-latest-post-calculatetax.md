---
title: "Adyen Checkout API v72 POST /calculateTax"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/calculateTax"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/calculateTax/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/calculateTax/2026-11-02.md"
tags: [adyen, checkout, api, tax, india]
---

## Overview

The 2026-12-27 Checkout API v72 TEST reference documents POST /calculateTax for Indian Liberalised Remittance Scheme Tax Collected at Source. Adyen calculates tax from the merchant’s taxable amount and the shopper’s declarations. A 200 confirms calculation request success only, without establishing payment authorization, capture or settlement (lines 5–10, 17–26, 30–36).

## Key takeaways

The request table requires merchantAccount, taxCalculationContext and taxableAmount. The context requires calculationType lrsTcs, taxCountryCode IN and lrs with remittancePurpose and sublimitStatus. The taxable amount requires a three-character ISO currency code and a positive integer value in minor units (2026-12-27, lines 14–26).

The 200 table marks taxCalculation, taxCalculationReference and taxCalculationToken optional. Within taxCalculation, totalTaxAmount sums the component taxes and totalAmount adds that sum to taxableAmount. For a subsequent /payments request, use taxCalculation.totalAmount as amount and the returned top-level token as taxCalculation.taxCalculationToken. The table does not guarantee both values in every 200 response (lines 30–55).

The token expires six hours after issuance by default. /payments rejects expired tokens. Call POST /calculateTax again for a new token. A 500 issues no tax token (lines 55, 110–111).

> [!warning] Contradiction
> Conflict between the documented calculationType values. The 2026-11-02 reference specified initially only LRS_TCS in the request and response context and gave LRS_TCS as a component type example (lines 19, 39, 44). The 2026-12-27 reference specifies lrsTcs in all three places (lines 19, 39, 44). Neither capture establishes when validation changed or whether both spellings work.
>
> The 2026-11-02 request gave uppercase declaration examples and no positive amount constraint (lines 20–26). On 2026-12-27 the reference identifies the declarations as the shopper’s, lists possible values, specifies ISO 3166-1 alpha-2 for IN and requires a value greater than zero (lines 20–26). Both retain the same TEST v72 operation, field types, requiredness markers and minor units (both dates, lines 5–26, 30–55).
>
> The 2026-11-02 wiki overview overstated the evidence by categorically ruling out payment submission or completion. Both captures describe a separate /payments instruction and establish only calculation request success here (2026-11-02 and 2026-12-27, lines 5–7, 30–36, 48–55). The November reference called the calculation informational initially and the token required in /payments. December omits those labels, clarifies the sums and specifies the nested payment token path, default six-hour lifetime, rejection on expiry and recalculation (both dates, lines 36–55). The omissions do not establish a change in payment requirements. The error codes and schemas remain unchanged, but December explicitly says a 500 issues no token where November described a processing failure (both dates, lines 58–120, especially 110–111).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

This 2026-11-02 [[adyen]] Checkout API Explorer capture documents `POST /calculateTax` on the listed TEST v72 server. It calculates applicable tax from a taxable amount and tax context; the page gives India Liberalised Remittance Scheme Tax Collected at Source (LRS TCS) as the initial supported case. The response describes a canonical calculation, an attempt reference and an opaque token for a subsequent `/payments` request. The endpoint itself does not submit or complete a payment. The URL's `latest` segment does not establish current version, LIVE availability or merchant eligibility.

### Key takeaways · 2026-11-02

- The request-body table marks `merchantAccount`, `taxCalculationContext` and `taxableAmount` required; it does not separately state whole-body requiredness. Inside the required context, `calculationType` (initially only `LRS_TCS`), `lrs` declarations (`remittancePurpose` and `sublimitStatus`) and `taxCountryCode` (initially only `IN`) are marked required. The taxable amount requires a three-character ISO `currency` and integer `value` in minor units. No default, numeric amount limit or alternate conditional field path is stated.
- The 200 schema marks top-level `taxCalculation`, `taxCalculationReference` and `taxCalculationToken` optional. The calculation is described as informational in the initial release. Within the optional calculation, the schema lists accepted merchant/context/taxable amount, individual tax components, `totalTaxAmount` and `totalAmount`; the schema marks `currency` and `value` required within `taxableAmount`, `totalAmount` and `totalTaxAmount` when each respective object is present. It lists `taxCalculations[].taxAmount` as optional without specifying child fields. The attempt reference identifies this calculation attempt; the token is described as opaque, encrypted and signed.
- The page directs a subsequent `/payments` request to use `taxCalculation.totalAmount` as `/payments.amount` and `taxCalculationToken` as the required token. Because the 200 response schema marks those containing fields optional, the page does not guarantee their presence in every success response. A successful calculation is not payment authorization, capture, settlement or tax remittance.
- The documented errors are 400 (request problem), 401 (authentication required), 403 (insufficient permissions), 422 (validation) and 500 (server processing). This endpoint page does not specify an idempotency header, token lifetime, deletion/reversal action, propagation timing or asynchronous payment outcome; those cannot be inferred from the calculation response.

### Detail locators · 2026-11-02

- Raw lines 5–10: endpoint purpose, downstream payment instruction and captured TEST v72 server.
- Raw lines 12–26: request-body field hierarchy, initial `LRS_TCS`/`IN` scope, declarations and minor-unit taxable amount.
- Raw lines 28–55: 200 response optional parents, nested amount fields, total and tax amounts, calculation reference and token.
- Raw lines 58–120: 400, 401, 403, 422 and 500 error descriptions and response schemas.

### Related · 2026-11-02

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-api-explorer-checkout-latest-post-payments]]

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/calculateTax/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/calculateTax/2026-11-02|Adyen Checkout API Explorer POST /calculateTax (captured 2026-11-02)]]
