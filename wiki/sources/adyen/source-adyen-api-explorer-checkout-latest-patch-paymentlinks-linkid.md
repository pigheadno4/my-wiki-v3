---
title: "Checkout API PATCH /paymentLinks/{linkId}: expire a payment link"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/patch/paymentLinks/(linkId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/patch/paymentLinks/(linkId)/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/patch/paymentLinks/(linkId)/2026-11-02.md"
tags: [adyen, checkout-api, pay-by-link, payment-links]
---

## Overview

The 2026-12-27 Checkout API Explorer reference documents PATCH /paymentLinks/{linkId} on the TEST v72 server. The API caller requests forced expiry of a specific payment link. The required path string linkId identifies the link. The request body marks status as required and lists only expired (lines 5–32).

## Key takeaways

HTTP 200 indicates request success. The response requires amount with currency and minor-unit value, id, merchantAccount, reference, status and url. The link status can be active, expired, completed or paymentPending. Expired prevents further use by shoppers. PaymentPending describes an asynchronous payment in progress. Link expiry establishes no payment reversal or capture outcome (lines 35–44, 157, 192, 200, 227, 244).

The response describes optional expiresAt with a default of 24 hours and a maximum of 70 days after creation. Reusable defaults to false, allowing one successful payment. Neither is a documented PATCH input (lines 20–23, 87, 203).

The optional response field fundRecipient.paymentMethod.storeClickToPayProfile concerns new-user enrollment. Its description requires shopperEmail, shopperName and telephoneNumber when true. This condition adds no expiry request fields (lines 102, 111, 137).

Errors cover request parsing, authentication, permissions, validation and server failure. The generic 422 example does not establish a returnUrl requirement for PATCH (lines 202, 247–314, 376–387).

> [!info] Documentation changes
> The 2026-11-02 response schema proceeded directly from srcTokenReference to storedPaymentMethodId under fundRecipient.paymentMethod (lines 102–111, 133–138). The 2026-12-27 schema inserts the optional boolean storeClickToPayProfile there (lines 102–111, 133–139). For new-user enrollment, its description says true requires shopperEmail, shopperName and telephoneNumber. Neither capture lists these as expiry inputs. Both retain the TEST v72 operation, required linkId, required status property and sole request value expired (both dates, lines 5–32). The remaining response fields, status values, error contracts and examples are unchanged (2026-11-02 lines 35–136, 137–399 and 2026-12-27 lines 35–136, 138–400). The 2026-11-02 wiki summary cited a separate guide for the assertion that forced expiry sets expiresAt to the current time. That timing cannot be established from either API reference. Both describe optional expiresAt and show a sample timestamp without a corresponding request time (2026-11-02 lines 87, 315–336 and 2026-12-27 lines 87, 316–337). The addition documents a response field without establishing when enrollment behavior became available or whether any card was stored.

## Related

- [[adyen]] · [[adyen-unified-commerce]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

This 2026-11-02-captured Checkout API reference documents `PATCH /paymentLinks/{linkId}` on the listed TEST v72 server, `https://checkout-test.adyen.com/v72`. It changes a particular payment link's status to `expired`, forcing its expiry. The path `linkId` identifies the link; it is separate from the payment `reference` returned in the link details and any payment `pspReference` in a generic error body. See [[adyen]] and [[adyen-unified-commerce]].

### Key takeaways · 2026-11-02

- **Request:** `linkId` is a required path string. The request body requires `status`; `expired` is its only listed value. The basic request example contains only `{"status":"expired"}` (raw lines 12–32). The page does not define a request idempotency key/header or another update operation.
- **Success:** HTTP 200 is described as a successful request and returns the payment-link object. Its required response fields are `amount` (with required `currency` and minor-unit `value`), `id`, `merchantAccount`, `reference`, `status`, and `url` (raw lines 35–44, 156, 191, 199, 226, 243). The response status vocabulary includes `active`, `expired`, `completed`, and `paymentPending`; the latter describes a shopper still making a payment in an asynchronous flow. The sample response has `status: "expired"` and `expiresAt` (raw lines 315–336). The linked [[source-adyen-docs-unified-commerce-pay-by-link-create-payment-links-api|Pay by Link API guide]] says forced expiry also sets `expiresAt` to the current date/time and illustrates both updated fields (its raw lines 3644–3648, 3839–3858).
- **Response detail, not PATCH inputs:** The large 200 schema describes link attributes, not additional request-body fields. It lists optional `expiresAt` with a 24-hour creation default and a 70-day maximum, optional `reusable` defaulting to `false` (one successful payment), and optional `updatedAt` (raw lines 87, 202, 242). These defaults and limits describe the link, not an ability to set them with this PATCH. Other response-only payment, shopper, split, tokenization and method fields, including nested or conditional requirements, are in raw lines 41–242.
- **Errors and boundary:** The page lists 400 malformed/understood request, 401 authentication required, 403 insufficient permission, 422 validation and 500 server error, with generic error fields and examples (raw lines 246–398). The 422 example says `Return URL is missing.`, but this PATCH request schema does not list `returnUrl`; do not infer a PATCH `returnUrl` requirement from that generic example. The page gives no authentication mechanism, idempotency contract or final payment/capture/refund outcome. An expired link is no longer usable for new payments; it does not establish reversal of an existing payment.

### Detail locators · 2026-11-02

- Purpose, TEST v72 server, path/body and request example: raw lines 5–32.
- Successful response schema, required/optional and conditional nested attributes: raw lines 33–243.
- Error schema and examples: raw lines 246–398.
- Successful example with link identity, status and expiry: raw lines 315–336.

### Related · 2026-11-02

- [[adyen]]
- [[adyen-unified-commerce]]
- [[adyen-online-payments]]
- [[source-adyen-docs-unified-commerce-pay-by-link-create-payment-links-api]]

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/patch/paymentLinks/(linkId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/patch/paymentLinks/(linkId)/2026-11-02|Checkout API PATCH payment link status, captured 2026-11-02]]
