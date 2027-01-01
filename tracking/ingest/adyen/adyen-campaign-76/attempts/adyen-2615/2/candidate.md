---
title: "Adyen Checkout API GET /storedPaymentMethods — stored-token listing"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/get/storedPaymentMethods"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/get/storedPaymentMethods/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/get/storedPaymentMethods/2026-09-15.md"
tags: [adyen, checkout-api, tokenization, stored-payment-methods]
---

## Overview

The 2026-12-27 Checkout API Explorer documents GET /storedPaymentMethods on the v72 test server. A merchant can retrieve available tokens and summaries for a shopper and use a token ID in later payment requests for that shopper. The calling API credential must have the API tokenise payment details role (lines 5–14).

## Key takeaways

The wiki identifies an unresolved discrepancy. The introduction places the shopper identifier in the path, but the displayed path has no placeholder and the query table marks merchantAccount and shopperReference optional. The merchant’s shopper reference must uniquely identify the shopper, contain at least three characters and exclude personally identifiable information (lines 5–7, 18–22).

A 200 confirms lookup success. All three top-level response fields are optional. Within an optional billingAddress, stateOrProvince is required for US and Canadian addresses despite its No marker (lines 26–43). Optional mandate details include UPI identifier history and provider debit permissions. See lines 57–79 for required children, conditions and defaults.

Optional stored-method fields include Oracle Payment Interface details and the original Mastercard transactionLinkId. When sending that ID, preserve it exactly and include a valid networkTxReference. Neither field is listed as a GET parameter (lines 18–22, 81–89). The Visa example illustrates three recurring models without guaranteeing support for every method (lines 88, 92–122).

> [!warning] Contradiction
> Conflict within both captures. The wiki finds that the introduction places the shopper identifier in the path while the displayed GET /storedPaymentMethods path has no placeholder and the table lists shopperReference as a query parameter (2026-09-15 lines 5–7, 14–18 and 2026-12-27 lines 5–7, 18–22). The 2026-10-30 wiki summary overstated what readers could determine from nested Yes markers alone. Within an optional billingAddress, both captures explicitly require stateOrProvince for the US and Canada despite its No marker (2026-09-15 lines 33–39 and 2026-12-27 lines 37–43). The wiki also finds that both captures describe holderName as a payment method code but illustrate it with a person’s name (2026-09-15 lines 48, 96 and 2026-12-27 lines 52, 106).
>
> The 2026-09-15 introduction specified no credential role. The 2026-12-27 reference explicitly requires API tokenise payment details for the same Checkout v72 test-server lookup (2026-09-15 lines 5–10 and 2026-12-27 lines 5–14). December adds optional mandate.previousMandateId and mandate.purposeCode for identifier history and scheme debit permissions, an optional stored-method opi object with optional issuerId and transToken, and optional transactionLinkId with instructions to send it unchanged alongside a valid networkTxReference (2026-09-15 lines 53–80 and 2026-12-27 lines 57–90).
>
> The query table, 200 response’s top-level fields, mandate defaults, recurring model values and Visa example remain unchanged (2026-09-15 lines 14–30, 70–72, 79–112 and 2026-12-27 lines 18–34, 76–78, 88–122). The documentation changes establish neither an enforcement date nor live availability.

## Related

- [[adyen]] · [[adyen-tokenization]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 API Explorer snapshot documents Checkout API `GET /storedPaymentMethods`: it lists any available tokens for a shopper's stored payment details, with summaries; a returned token ID can be used in later payment requests for that shopper. It is a token lookup, rather than a token-creation, deletion, or payment-outcome operation. The captured server is `https://checkout-test.adyen.com/v72` even though the canonical route contains `latest`. See [[adyen-tokenization]] and [[adyen]].

### Key takeaways · 2026-09-15

- The query-parameter table marks both `merchantAccount` and `shopperReference` as **No** under Required. It defines `shopperReference` as the merchant's shopper-unique reference, minimum three characters, without personally identifiable information such as a name or email. The opening prose instead says the shopper is identified **in the path**; the displayed endpoint is `GET /storedPaymentMethods` and the parameter section shows only query parameters. This snapshot does not resolve that placement discrepancy or justify treating table optionality as a complete operational request recipe.
- The documented `200 Success` means the request succeeded. Its response body has optional `merchantAccount`, `shopperReference`, and `storedPaymentMethods` fields. Each stored-method object may expose `id`, `type`, display/card/bank summary, `supportedRecurringProcessingModels`, and optional mandate details; the nested Yes markers apply within an included billing-address or mandate object, not to the whole response or request.
- `supportedRecurringProcessingModels` is described with `Subscription`, `CardOnFile`, and `UnscheduledCardOnFile`; the example includes all three for one card. The example does not guarantee that every returned method supports every model. No error response, authentication prerequisite, live server, token-creation result, or payment authorization/capture outcome is documented on this captured page.

### Detail locators · 2026-09-15

- Endpoint purpose and captured v72 test server: raw lines 5–10.
- Request query parameters and path/query discrepancy: raw lines 5–7 and 12–18.
- `200 Success`, response top-level fields, token `id`, card/bank summaries and nested address/mandate schema: raw lines 20–80.
- Processing-model descriptions and illustrative response example: raw lines 79 and 82–112.

### Related · 2026-09-15

- Company: [[adyen]]
- Main concept: [[adyen-tokenization]]
- Related guide: [[source-adyen-docs-online-payments-tokenization-managing-tokens]]

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/get/storedPaymentMethods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/get/storedPaymentMethods/2026-09-15|Checkout API GET /storedPaymentMethods (2026-09-15)]]
