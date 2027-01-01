---
title: "Adyen Checkout API POST /storedPaymentMethods (captured v72)"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/storedPaymentMethods"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/storedPaymentMethods/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/storedPaymentMethods/2026-09-15.md"
tags: [adyen, checkout-api, tokenization, stored-payment-methods]
---

## Overview

The December 27, 2026 Checkout API Explorer documents POST /storedPaymentMethods on the v72 test server. A merchant uses this operation to create a token for a shopper’s future payments. The merchant’s API credential must have the API tokenise payment details role. A 201 response confirms resource creation, without establishing payment authorization or a successful future charge (lines 5–14, 92–93).

## Key takeaways

The request requires merchantAccount, paymentMethod, recurringProcessingModel and a unique shopperReference. The optional Idempotency-Key has a 64-character maximum. The card fields are individually optional, although the type description specifies scheme. Collect raw card data only with full PCI compliance (lines 18–49).

Optional Oracle Payment Interface flags request an issuer ID or, when the payment creates a stored payment method, a transaction token. Send the original Mastercard paymentMethod.transactionLinkId unchanged as 22 printable ASCII characters. Adyen ignores it for other methods, invalid formats or missing or invalid paymentMethod.networkTxReference (lines 28–30, 42–44, 145–147).

The response id is optional. For UPI mandates, previousMandateId can identify the original mandate number after a provider move. Purpose code 14 restricts debits to the registering provider and AZ permits any provider. The response shopperReference description requires at least three characters, case sensitivity and no personal information (lines 117, 120–142, 150).

> [!warning] Contradiction
> Conflict within both captures concerns the response examples. The wiki’s October 30, 2026 summary described masked card details without flagging that the response table specifies a two-digit expiryYear while both examples show 2030. The table also describes holderName as a payment method code while the examples show a person’s name (2026-09-15 lines 102, 106, 147–153, 160–166 and 2026-12-27 lines 111, 115, 162–168, 175–181). The earlier summary’s singular description of creation was too narrow. Both 201 descriptions allow one or more new resources, and neither guarantees an id (2026-09-15 lines 83–84, 108 and 2026-12-27 lines 92–93, 117).
>
> The September 15 reference listed no credential role. December 27 explicitly requires API tokenise payment details for the same Checkout v72 test operation (2026-09-15 lines 5–17 and 2026-12-27 lines 5–21). December adds optional OPI request flags and response fields, request paymentMethod.networkTxReference and paymentMethod.transactionLinkId, response transactionLinkId and mandate.previousMandateId and mandate.purposeCode. The top-level response networkTxReference already existed (2026-09-15 lines 20–40, 111–138 and 2026-12-27 lines 24–49, 120–153). The four required request properties, recurring models, PCI restrictions and encrypted and unencrypted examples remain unchanged (2026-09-15 lines 20–80, 140–168 and 2026-12-27 lines 24–89, 155–183). These additions establish documentation changes without dating enforcement or proving live eligibility.

## Related

- [[adyen]] · [[adyen-tokenization]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This captured [[adyen]] Checkout API Explorer reference describes `POST /storedPaymentMethods`: creating a shopper-linked token for stored payment details that can be used for future payments. Its listed server is `https://checkout-test.adyen.com/v72`; the `latest` URL is not evidence of a newer or current version. This is a token-creation contract, not a payment authorization or future-payment result. See [[adyen-tokenization]].

### Key takeaways · 2026-09-15

- The request schema marks `merchantAccount`, `paymentMethod`, `recurringProcessingModel`, and `shopperReference` required. The model distinguishes `Subscription`, `CardOnFile`, and `UnscheduledCardOnFile`; see the source's request-body table for their definitions. The card fields nested under `paymentMethod` are individually shown as optional in this capture, while its `type` description says to set `scheme`.
- Raw `cvc`, `expiryMonth`, `expiryYear`, and `number` fields each carry the fully PCI-compliant collection qualification. The encrypted and unencrypted card examples are examples, not an expanded required-property list.
- `201 Success` says a resource was created. The response schema's optional `id` is the stored payment method identifier; its examples show that ID with masked card details and `shopperReference`. This response alone does not establish a payment authorization, settlement, or later successful token charge.
- This endpoint capture does not state shopper-consent or account-eligibility rules. Consult the broader [[adyen-tokenization]] guides for those separate conditions before treating a stored-token flow as complete.

### Detail locators · 2026-09-15

- Server and idempotency header: raw lines 9–17.
- Request properties, recurring models, PCI qualification, and request examples: raw lines 20–80.
- `201` response and optional stored-method fields, including `id`, mandate details, and supported models: raw lines 81–138; response examples: lines 140–168.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/storedPaymentMethods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/storedPaymentMethods/2026-09-15|Checkout API Explorer POST /storedPaymentMethods capture]]
