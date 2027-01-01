---
title: "Adyen Checkout API POST /paymentLinks (captured v72)"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/paymentLinks"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/paymentLinks/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/paymentLinks/2026-09-15.md"
tags: [adyen, checkout, pay-by-link, payment-links, api-explorer]
---

## Overview

The 2026-12-27 Checkout API Explorer shows POST /paymentLinks on the TEST v72 server. The merchant requests a Pay by Link page for a merchant account. The shopper can pay through the returned URL. A 201 confirms link creation, without establishing payment authorization, capture or settlement (lines 5–12, 175, 261–270, 383, 453, 470).

## Key takeaways

The request table requires amount with currency and a minor-unit value, merchantAccount and reference. It does not separately mark the body required. The optional Idempotency-Key allows 64 characters. Method presentation depends on currency and country, although countryCode is optional (lines 7, 16–28, 60, 175, 183).

Expiry defaults to 24 hours after creation, with a 70-day maximum. Reuse defaults to false, allowing one successful payment. An optional returnUrl enables shopper-selected redirection through Continue after payment. The generic 422 example gives no conditions for its missing-URL error (lines 71, 185–186, 620–631).

For new-user enrollment, setting fundRecipient.paymentMethod.storeClickToPayProfile to true requires shopperEmail, shopperName and telephoneNumber in the request. Protect uses optional lineItems[].riskCategory for custom risk rules (lines 86, 95, 121, 146, 163). Method-specific item, name and authentication requirements appear at lines 146, 194–196 and 212–224. Storage modes and recurring models appear at lines 182 and 211.

> [!info] Documentation changes
> The 2026-09-15 request and 201 tables lacked two optional fields now documented in both tables. Compare 2026-09-15 lines 117–123, 159–163, 357–363 and 400–404 with 2026-12-27 lines 117–124, 160–165, 359–366 and 403–408. The new boolean fundRecipient.paymentMethod.storeClickToPayProfile controls card storage during new-user Click to Pay enrollment. True requires shopperEmail, shopperName and telephoneNumber in the request. The new string lineItems[].riskCategory supplies free text for Protect custom risk rules. Neither addition establishes a rollout date or a successful enrollment or risk decision. The TEST v72 operation, expiry, reuse, link statuses and examples remain unchanged (2026-09-15 lines 5–19, 71, 183–184, 224–256, 449, 538–640 and 2026-12-27 lines 5–19, 71, 185–186, 226–258, 453, 542–644). The wiki summary ingested on 2026-10-30 overstated the 2026-09-15 evidence by calling the generic missing-return-URL example an unresolved conflict with the schema. Both captures mark returnUrl optional, omit it from the basic request and give no trigger beyond the generic validation example (2026-09-15 lines 183, 224–256, 511–512, 616–627 and 2026-12-27 lines 185, 226–258, 515–516, 620–631). The example establishes neither a universal requirement nor the circumstances in which omission fails.

## Related

- [[adyen]] · [[adyen-unified-commerce]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 API Explorer snapshot documents Checkout API `POST /paymentLinks` on the displayed test `https://checkout-test.adyen.com/v72` server. It creates a payment-link object and URL for an Adyen-hosted Pay by Link page, with presented methods dependent on request currency and country. It does not itself execute or confirm a shopper payment. See [[adyen]] and [[adyen-unified-commerce]].

### Key takeaways · 2026-09-15

- The request property table marks `amount` (with currency and minor-unit value), `merchantAccount`, and `reference` required. `countryCode` is optional in the table even though the introduction says method presentation depends on currency and country. The optional `Idempotency-Key` header has a 64-character maximum. Nested `Yes` marks apply within optional parent objects; the page does not separately declare the entire request body required.
- `expiresAt` defaults to 24 hours after creation and can be no later than 70 days after creation. `reusable` defaults to false, which permits one successful payment only; true requests a reusable link. `returnUrl` is marked optional and, when supplied, shows a Continue button for shopper-selected redirection. A 422 example says “Return URL is missing,” an unresolved conflict with that optional mark; do not generalize the example into a universal requirement.
- Conditional request fields include `lineItems` for listed buy-now-pay-later methods, `shopperName` for certain methods or PayPal Seller Protection, `recurringProcessingModel` when `storePaymentMethodMode` is `askForConsent` or `enabled`, and specified phone data for Visa/JCB 3DS authentication without shopper email. `requiredShopperFields` can request named fields on the hosted page. The metadata table gives 20-pair/20-character-key limits and reserved `checkout.linkId` behavior.
- The `201` response identifies the link with `id`, gives its shopper-facing `url`, and includes a link `status` such as `active`, `expired`, `completed` or `paymentPending`. `paymentPending` denotes an unfinished asynchronous shopper flow. This response is link creation, not payment authorization, manual capture or settlement; even a link status should not be collapsed into those financial events. The page lists 400, 401, 403, 422 and 500 error schemas/examples, which are request/error outcomes rather than payment results.
- The captured `latest` URL displays a test v72 server. It does not establish current latest version, live merchant eligibility or any actual link/payment execution. Related GET/PATCH routes have separate contracts; this page alone supplies no detail for their behavior.

### Detail locators · 2026-09-15

- Purpose and displayed server: raw lines 5–12. Header: 16–19.
- Request schema: 22–222; core fields 26–28, 173, 181; expiry/reuse/return 71, 183–184; conditional fields 145, 175, 180, 182, 192, 209–220. Request example: 224–256.
- Response 201 schema: 257–466; link identity 380, statuses 449, URL 466. Error schemas: 469–536. Response and error examples: 538–640, including 422 return-URL tension at 616–627.

### Related · 2026-09-15

- [[source-adyen-docs-unified-commerce-pay-by-link-create-payment-links-api]] — broader API integration guide with webhook, reuse and forced-expiry routes.
- [[adyen-unified-commerce]] — provider concept and reciprocal source route.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/paymentLinks/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/paymentLinks/2026-09-15|Checkout API POST /paymentLinks snapshot (2026-09-15)]]
