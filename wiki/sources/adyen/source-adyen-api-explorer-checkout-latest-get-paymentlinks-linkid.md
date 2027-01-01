---
title: "Adyen Checkout API v72: Get a payment link"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/get/paymentLinks/(linkId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/get/paymentLinks/(linkId)/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/get/paymentLinks/(linkId)/2026-11-02.md"
tags: [adyen, checkout-api, pay-by-link, payment-links]
---

## Overview

The 2026-12-27 Checkout API Explorer documents TEST v72 GET /paymentLinks/{linkId}. The API caller retrieves a payment link using its unique string ID, the only listed request parameter. HTTP 200 confirms that the lookup succeeded. The required response fields are amount with currency and minor-unit value, id, merchantAccount, reference, status and the shopper-facing url. The reference identifies the payment in future status communications (lines 5–30, 143, 178, 186, 213 and 230).

## Key takeaways

The link can be active, expired, completed by the shopper or paymentPending during an asynchronous payment. These states do not establish capture or settlement. Expiry defaults to 24 hours after creation with a 70-day maximum. Reuse defaults to false, allowing one successful payment (2026-12-27 lines 73, 189 and 213).

The optional response field fundRecipient.paymentMethod.storeClickToPayProfile concerns new-user enrollment. When true, its description requires shopperEmail, shopperName and telephoneNumber in the request. The GET lists no request body (lines 12–24, 88, 97 and 123).

See lines 149, 185, 197–199 and 215–228 for payment-method, storage and authentication conditions. Lines 233–300 describe errors and lines 302–386 give illustrative responses.

> [!info] Documentation changes
> The 2026-11-02 response schema went directly from srcTokenReference to storedPaymentMethodId under fundRecipient.paymentMethod (lines 88, 97 and 119–124). The 2026-12-27 schema inserts optional boolean storeClickToPayProfile between them (lines 88, 97 and 119–125). For new-user enrollment, true means storing the shopper’s card in their Click to Pay profile and requires shopperEmail, shopperName and telephoneNumber in the request. This documents a response field and a conditional request description without adding GET inputs or establishing when enrollment became available. The TEST v72 lookup, existing required fields, link statuses, errors and examples remain unchanged (2026-11-02 lines 5–122 and 123–385, 2026-12-27 lines 5–122 and 124–386). The 2026-11-02 wiki overstated ownership by calling reference the merchant’s reference. Both captures say only that it uniquely identifies the payment in future status communications (2026-11-02 line 185, 2026-12-27 line 186).

## Related

- [[adyen]] · [[adyen-unified-commerce]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

Captured 2026-11-02 API Explorer reference for Checkout TEST v72 `GET /paymentLinks/{linkId}`. It retrieves payment-link details by the link's unique `id`; the required `linkId` path parameter identifies the link, while the required response `reference` is the merchant's reference for identifying the payment in later status communications. This is a payment-link lookup, not a payment-session, token, payment modification or payment-outcome endpoint.

### Key takeaways · 2026-11-02

- The listed server is `https://checkout-test.adyen.com/v72`. A successful HTTP 200 means the lookup request succeeded; it does not attest to a live endpoint, successful authorization, capture, settlement or final financial result.
- Required top-level 200 response properties are `amount` (with required `currency` and minor-unit `value`), `id`, `merchantAccount`, `reference`, `status`, and shopper-facing `url`. `linkId` is the only listed request parameter; no request body or idempotency header is specified on this captured GET page.
- The exact link statuses are `active` (usable for payments), `expired` (expiry passed; no longer usable), `completed` (shopper completed the payment), and `paymentPending` (shopper is making a payment in an asynchronous flow). In particular, `paymentPending` is not a final payment outcome. Do not equate a link's `completed` label with capture or settlement.
- The response schema describes optional `expiresAt` with a default of 24 hours after creation and a maximum 70 days after creation, and optional `reusable` defaulting to `false`, meaning one successful payment only. These describe link settings, not a new default applied by this GET.
- Optional response properties have their own conditions: for example, `recurringProcessingModel` is required when `storePaymentMethodMode` is `askForConsent` or `enabled`; `lineItems` is required for listed BNPL methods; `shopperName` is required for some methods or PayPal Seller Protection. Nested `Yes` fields belong to their parent objects; they do not make every optional parent required.
- The page lists HTTP 400 (request problem), 401 (authentication required), 403 (insufficient permissions), 422 (validation error) and 500 (server processing failure). Their response properties are optional in the schema, and example codes/messages are examples, not a full failure contract. The page gives no deletion, propagation, reversal, retry, or idempotency guarantee.

### Detail locators · 2026-11-02

- Request identity, TEST v72 server, path parameter and 200 meaning: raw lines 5–22.
- Complete 200 schema, including optional nested fields, conditions, limits, statuses and URL: raw lines 24–229. The response example is at lines 301–322.
- Link expiry, reuse, reference and status: raw lines 72–73, 177–188 and 212–229.
- HTTP errors and their schemas: raw lines 232–300; illustrative error responses: lines 324–384.

### Related · 2026-11-02

- [[adyen]]
- [[adyen-unified-commerce]] — Pay by Link source route and wider commerce context.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/get/paymentLinks/(linkId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/get/paymentLinks/(linkId)/2026-11-02|Checkout API v72 GET payment link, captured 2026-11-02]]
