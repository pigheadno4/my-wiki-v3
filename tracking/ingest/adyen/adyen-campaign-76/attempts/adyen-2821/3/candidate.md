---
title: "Adyen Management API: List merchant payment method settings"
type: source
date_ingested: 2026-11-06
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/merchants/(merchantId)/paymentMethodSettings"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/merchants/(merchantId)/paymentMethodSettings/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/merchants/(merchantId)/paymentMethodSettings/2026-11-05.md"
tags: [adyen, management-api, payment-methods, merchant-accounts]
---

## Overview

The 2026-12-27 Management API reference documents GET /merchants/{merchantId}/paymentMethodSettings on the v3 TEST server. The caller’s API credential needs the Management API—Payment methods read role to list payment method details for the merchant account identified by the required merchantId. Optional businessLineId and storeId filters narrow the results. Optional pageNumber and pageSize control pagination. The default page size is 10 and the maximum is 100 (lines 5–30).

## Key takeaways

A 200 response requires itemsTotal and pagesTotal. Both data and _links are optional. Each data item requires id. Within _links, first, last and self are required. Each entry in optional associatedPaymentMethods requires enabled, id and type (lines 34–51, 72–75, 118, 214–216).

The response marks businessLineId optional but describes it as required for platform models. Adyen sets allowed to true after screening the merchant account. Separate optional fields report enabled, type (variant) and verificationStatus. The latter can be valid, pending, invalid or rejected. These fields do not establish live payment success (lines 63, 81, 107, 197, 202).

Method-specific settings include network processing modes, Boncard terminal identification, Plaid and Pix options (lines 52–55, 79–80, 145–154, 166–172, 183–186). The reference also lists 204 without content and errors 400, 401, 403, 422, 429 and 500 (lines 219–339).

> [!info] Documentation changes
> The 2026-11-05 response listed processingType and transactionDescription for accel, nyce, pulse and star (lines 52–54, 142–144, 159–161, 172–174). The 2026-12-27 response adds optional networkProcessingMode to each (lines 52–55, 145–148, 169–172, 183–186). With auth, the merchant must manually capture the funds if automatic capture is not configured for the transaction. With sale, capture happens automatically with authorization. The existing processingType values remain pos, billpay and ecom.
>
> The 2026-12-27 response adds optional boncard, paybybank_plaid_ca and pix objects (lines 76–81, 149–155, 163–169), absent from the corresponding 2026-11-05 passages (lines 75–78, 145–148, 156–159). Boncard assigns the merchant a terminal ID of 6–10 alphanumeric characters. The additional Plaid object has optional logo and transactionDescription fields. The Pix flags describe Pix Pay by Bank and Pix Recurring configurations.
>
> The 2026-11-05 response listed data[].valuelink.terminalId as an optional string (lines 186–190). The 2026-12-27 reference retains alternateMerchantNumber, authorisationMid and pinSupport under valuelink, then proceeds directly to verificationStatus without listing terminalId (lines 198–202). This omission establishes neither runtime removal nor deprecation. The separately added boncard.terminalId (2026-12-27 lines 79–80) is not documented as a replacement.
>
> The brief descriptions of afterpayTouch.supportEmail and ebt.fnaNumber on 2026-11-05 (lines 57–59, 98–99) expand on 2026-12-27 (lines 58–60, 101–102). Afterpay uses the merchant’s customer support email as its contact for the merchant. The reference directs merchants to use a real, monitored address and prohibits placeholder, no-reply, internal and personal addresses. The EBT FNA number is described as seven digits. Both fields remain optional in the response.
>
> The operation, credential role, v3 TEST server, parameters, pagination and response codes remain unchanged (2026-11-05 lines 5–51, 203–328 and 2026-12-27 lines 5–51, 214–339). The 2026-11-06 wiki overstated the evidence by describing the snapshot as evidence of merchant configuration and status. Both captures document a response schema with optional data and status fields. Neither shows an actual merchant account result (2026-11-05 lines 34–51, 62, 104, 191 and 2026-12-27 lines 34–51, 63, 107, 202). The documentation changes establish no rollout date, merchant eligibility or completed payment.

## Related

- [[adyen]] · [[adyen-payment-method-variants]]

## Historical snapshot · 2026-11-05

The following summary and its line numbers refer to the 2026-11-05 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-05

The captured Management API `GET /merchants/{merchantId}/paymentMethodSettings` returns details for the merchant account's payment methods. The pinned reference lists the v3 TEST server `https://management-test.adyen.com/v3` and requires an API credential with the Management API—Payment methods read role. The required path `merchantId` identifies the merchant account. See [[adyen]] and [[adyen-payment-method-variants]].

### Key takeaways · 2026-11-05

- Optional query filters are `businessLineId` and `storeId`; optional `pageNumber` and `pageSize` control pagination. `pageSize` defaults to 10 and has a maximum of 100.
- A 200 response has optional `data` entries and pagination `_links`, with required top-level `itemsTotal` and `pagesTotal`. Each returned method has a required resource `id`; optional fields include `type` (variant), `enabled`, `allowed`, `verificationStatus`, `storeIds`, countries/currencies and method-specific settings. The response table marks `businessLineId` optional, but its description says it is required for a platform model. The optional `businessLineId` query filter is a separate parameter. The reference says `allowed` becomes true after Adyen screens the merchant account; `verificationStatus` can be `valid`, `pending`, `invalid` or `rejected`. `typesWithErrors` can identify methods not successfully requested.
- The readback is configuration and status evidence for the returned scope and snapshot. An `enabled` flag alone is not the same as Adyen's `allowed` screening flag or a `valid` verification status, and this endpoint does not itself execute a payment or establish live acceptance, capture, settlement or compliance.
- The reference also lists 204 with no content; 400, 401, 403, 422, 429 and 500 errors. No request body, mutation, idempotency key or activation transition is documented for this GET.

### Detail locators · 2026-11-05

- Purpose, credential role, TEST server, path and query parameters: raw lines 5–30.
- Pagination, payment-method result fields and method-specific settings: raw lines 32–205. See especially `allowed` (line 62), conditional `businessLineId` (line 78), `enabled` (104), resource `id` (115), `type` (185), `verificationStatus` (191), totals and `typesWithErrors` (203–205).
- Success and error response schemas: raw lines 208–328.

### Related · 2026-11-05

- [[adyen-payment-method-variants]]
- [[adyen-api-access]]

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/merchants/(merchantId)/paymentMethodSettings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/merchants/(merchantId)/paymentMethodSettings/2026-11-05|Adyen Management API merchant payment method settings list, captured 2026-11-05]]
