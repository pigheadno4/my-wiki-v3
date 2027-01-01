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

The 2026-12-27 Checkout API v72 reference describes how a merchant checks a shopper’s remaining gift-card balance through POST /paymentMethods/balance. It lists the test server. The inquiry establishes neither payment authorization nor capture or live eligibility (lines 5–10, 295–316).

## Key takeaways

The request table requires merchantAccount, paymentMethod with gift-card details, and amount with a three-character ISO currency code and integer minor-unit value. It gives no separate whole-body requirement. The optional Idempotency-Key permits up to 64 characters (lines 14–22, 47–49, 128, 149).

The browserInfo guidance applies to the later /payments request. Include complete browserInfo for browser-based 3D Secure 2 payments. Mobile app integrations that can be routed to a 3D Secure 2 redirect must include userAgent and acceptHeader. Native app 3D Secure 2 authentication does not require browserInfo. The merchant usually collects browserInfo on the client and must validate its presence and completeness where applicable on its server before submitting the payment (lines 79–88).

HTTP 200 requires balance with currency and value, plus resultCode. Success confirms the check. NotEnoughBalance commonly indicates insufficient balance or a currency mismatch. Failed indicates a failed check. Optional transactionLimit gives the single-transaction spending limit for some gift cards. The wiki identifies inconsistent cancellation and authorization wording in the response table (lines 295–316). Error schemas appear at lines 319–386 and examples at lines 260–292 and 388–477.

> [!info] Documentation changes
> On 2026-09-15, line 79 described full browserInfo for web 3D Secure and userAgent and acceptHeader for mobile support of a possible 3D Secure 2 redirect without identifying the payment operation. On 2026-12-27, line 79 expressly assigns the guidance to the later /payments request and excludes the balance inquiry. Browser-based 3D Secure 2 payments require complete browserInfo. The two-field instruction applies to mobile app integrations that can be routed to a 3D Secure 2 redirect. Native app 3D Secure 2 authentication does not require browserInfo. December adds that the merchant must validate the presence and completeness of applicable browserInfo on its server before submitting the payment. The field is usually collected on the client. Both dates retain the optional parent, nested requirement markers and default of true for omitted javaScriptEnabled (lines 79–88 in each).
>
> The 2026-10-30 wiki’s description of the September table as the full request schema was too broad if read as a complete set of inquiry requirements. September already included instructions specific to BIN or card verification and 3D Secure. December explicitly separates the browserInfo payment guidance from the inquiry (2026-09-15 and 2026-12-27, lines 43–49, 79–88 and 256).
>
> Apart from the fetch date at line 2 and the browserInfo description, December only adds spacing before the unchanged false default for threeDSAuthenticationOnly at line 256. Both captures retain the v72 test operation, field types, required markers, enums, response codes and examples (2026-09-15 and 2026-12-27, lines 5–78, 80–255 and 256–477). The revised wording establishes no change in runtime enforcement or live availability.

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
