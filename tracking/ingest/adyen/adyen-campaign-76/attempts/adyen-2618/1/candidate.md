---
title: "Adyen Checkout API v72: POST /paymentMethods/balance"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/paymentMethods/balance"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/paymentMethods/balance/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/paymentMethods/balance/2026-09-15.md"
tags: [adyen, checkout-api, gift-cards, balance-inquiry]
---

## Overview

The 2026-12-27 Checkout API v72 reference describes how a merchant checks a shopper’s remaining gift-card balance through POST /paymentMethods/balance. It lists the test server. A balance check establishes neither payment authorization nor capture or live eligibility (lines 5–10, 293–316).

## Key takeaways

The request table requires merchantAccount, paymentMethod with the gift-card details, and amount with a three-character ISO currency code and integer value in minor units. It gives no separate whole-body requirement. The optional Idempotency-Key allows up to 64 characters (lines 14–22, 47–49, 128, 149).

The browserInfo guidance applies to a later /payments request. For browser-based 3D Secure 2 payments, include the complete object. For mobile apps that may redirect, include userAgent and acceptHeader. Native app 3D Secure 2 authentication does not require it. Validate applicable client-collected data on the server before payment submission (lines 79–88).

HTTP 200 requires balance with currency and value, plus resultCode. Success confirms the check. NotEnoughBalance commonly indicates insufficient funds or a currency mismatch. Failed indicates a failed check. Some gift cards have an optional single-transaction limit. The cancellation label and refusalReason authorization wording conflict with the inquiry context (lines 295–316). Error schemas are at lines 319–386 and examples at lines 260–292 and 388–477.

> [!info] Documentation changes
> On 2026-09-15, line 79 described full browserInfo for web 3D Secure and two mobile fields for redirect support without distinguishing the balance inquiry from payment submission. On 2026-12-27, line 79 explicitly assigns this guidance to the later /payments request, limits the mobile redirect instruction to apps that may redirect, exempts native app 3D Secure 2 authentication from browserInfo and adds server validation before payment submission. Both captures mark the parent optional and retain the same nested markers and javaScriptEnabled default of true (lines 79–88 in each). The 2026-10-30 wiki’s description of the September table as the full request schema needs qualification. The table includes guidance for other operations, and its nested requirements cannot all be applied to a gift-card inquiry (2026-09-15 and 2026-12-27, lines 43–49, 79–88, 149 and 256). Both captures retain the same v72 test operation, request and response fields, result values and examples (lines 5–78 and 80–477 in each). Line 256 only adds spacing before the unchanged false default for threeDSAuthenticationOnly. Neither capture establishes a change in runtime enforcement.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Captured API Explorer reference for Checkout API `POST /paymentMethods/balance`: retrieve the remaining balance on a shopper's gift card by sending its details in `paymentMethod`. The page shows the test server at `https://checkout-test.adyen.com/v72`; `latest` in the URL does not establish a newer version or live availability. This is a balance inquiry, not evidence of payment authorization or capture. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- The request table marks `amount`, `merchantAccount`, and `paymentMethod` required. The nested `amount.currency` and `amount.value` are marked required within `amount`; `paymentMethod` contains the method type and method-specific details. The page does not separately state whole-body requiredness. The request examples use Givex card details and show a EUR 10 request beside a EUR 100 not-enough example; examples are illustrative, not universal card-field rules.
- A 200 response has a required `balance` object with currency and minor-unit value and a required `resultCode`. `Success` means the balance check succeeded; `NotEnoughBalance` commonly means the card balance is below the requested amount or its currency differs; `Failed` means the check failed. Optional `transactionLimit` is the maximum spendable amount for one transaction for some gift cards. An HTTP 200 alone therefore does not mean enough balance or a completed payment.
- The response table calls `resultCode` the result of a "cancellation request" even though the endpoint title, description and enum explanations describe a balance check. Treat that label as an internal source inconsistency, not a cancellation operation. The optional `refusalReason` wording also discusses authorization; this reference alone does not establish authorization semantics for the balance inquiry.
- The documented non-200 cases are 400 unreadable request, 401 authentication required, 403 insufficient permissions, 422 validation error and 500 server processing failure. The listed error fields are optional in the schema.

### Detail locators · 2026-09-15

- Purpose, test v72 server and idempotency header: pinned raw lines 5–17.
- Full request schema, including conditional fields and nested requiredness: pinned raw lines 20–258. Gift-card examples: lines 260–292.
- 200 response schema and result values: pinned raw lines 293–316. Error schemas: lines 319–386. Response examples: lines 388–477.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider online-payment concept and source route.
- [[adyen-pos-gift-cards]] — separate Terminal API gift-card context; its POS behavior does not govern this Checkout endpoint.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/paymentMethods/balance/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/paymentMethods/balance/2026-09-15|Checkout API POST /paymentMethods/balance captured 2026-09-15]]
