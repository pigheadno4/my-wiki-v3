---
title: "Adyen Checkout API v72 overview"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/overview"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/overview/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/overview/2026-09-14.md"
tags: [adyen, checkout-api, online-payments, api-reference]
---

## Overview

The 2026-12-27 capture identifies Checkout API v72 as Adyen’s API for initiating and authorising online payments with cards, mobile wallets and local payment methods. It provides API-wide access instructions and an endpoint directory (lines 5–13, 75–110). The latest URL does not establish which version is current after that date.

## Key takeaways

Callers must supply their Customer Area API key in the X-API-Key header on every Checkout API request. Endpoint URLs use a vXX version suffix. The test payment example ends in /v72/payments, while the listed test server ends in /v72 (lines 11–26, 72–73).

Live access requires a live Customer Area API key and a URL containing the company account’s unique prefix. The live payment example uses /checkout/v72/payments. Adyen directs callers to Developers > API URLs > Prefix in the live Customer Area and to the go-live checklist (lines 56–66).

The directory covers sessions, payment initiation and modification, orders, stored payment tokens and other operations, including tax calculation and shopper tax identification verification (lines 75–110). Its summaries provide no endpoint-specific schemas, response codes or confirmation of successful execution.

> [!info] Documentation changes
> On 2026-09-14, the Checkout API v72 directory ended with DELETE /storedPaymentMethods/{storedPaymentMethodId} and POST /validateShopperId (lines 107–108). On 2026-12-27, it adds POST /calculateTax at line 108 and POST /verifyShopperTaxIdentification at line 110. Token deletion remains at line 107 and shopper ID validation moves to line 109. The API description, authentication, versioning, environment guidance, examples and preceding directory entries are unchanged (both captures, lines 5–107). The earlier wiki summary abbreviated the test payment example to the server URL. In both captures, line 26 includes /v72/payments and line 73 gives the server base ending in /v72. The additions establish a wider documented inventory without dating deployment or establishing endpoint contracts or live eligibility.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-14

The following summary and its line numbers refer to the 2026-09-14 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-14

This 2026-09-14 capture of Adyen's Checkout API **v72** overview describes the API for initiating and authorising online card, wallet, and local-method payments. It is an API-level reference and endpoint directory, linked to [[adyen]] and [[adyen-online-payments]]. The URL contains `latest`, but the captured content and example paths say **v72**; this snapshot does not establish a later current version.

### Key takeaways · 2026-09-14

- Each Checkout API request uses an API key in the `X-API-Key` header (raw lines 11–18). The version suffix is `vXX`; the captured test example and Servers entry use `https://checkout-test.adyen.com/v72` (lines 20–26, 72–73).
- For live access, the page specifies a key from the live Customer Area and a company-specific `{PREFIX}` in the live endpoint URL; it points to Customer Area **Developers > API URLs > Prefix** and a go-live checklist (lines 56–66). These are prerequisites stated by the page, not evidence of an account's live eligibility or executed transaction.
- The General endpoint table routes to payment sessions, payment-method discovery, payments and details, stored payment methods, orders, payment modifications, payment links, Apple Pay sessions, PayPal order updates, donations, and other operations (lines 75–108). Method and path labels are navigation; this overview gives no endpoint-specific request or response schema, required fields, eligibility, or outcome guarantee.

### Detail locators · 2026-09-14

- API purpose, authentication, versioning, libraries, Postman, live setup: raw lines 5–70.
- Test server and complete method/path/summary inventory: raw lines 72–108.
- For behavior or schema, read the corresponding endpoint reference and relevant integration guide; an endpoint listed here alone does not establish its contract.

### Related · 2026-09-14

- [[adyen-online-payments]] — online integration context and provider guide routes.
- [[source-adyen-docs-online-payments-build-your-integration-sessions-flow]] — separate Sessions integration guide.
- [[source-adyen-docs-online-payments-build-your-integration-advanced-flow]] — separate Advanced integration guide.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/overview/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/overview/2026-09-14|Checkout API v72 overview, captured 2026-09-14]]
