---
title: "Adyen ANCV payment method overview"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/ancv"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/ancv/2026-12-27.md"
  - "adyen/docs/payment-methods/ancv/2026-09-15.md"
tags: [adyen, ancv, france, holiday-vouchers, partial-payments, online-payments]
---

## Overview

ANCV lets shoppers pay online with French holiday vouchers. Adyen acts as the gateway. Merchants must contract directly with ANCV, which handles settlement and reporting. The guide lists France, EUR and the await flow for prepaid and gift cards (2026-12-27, lines 23–29).

## Key takeaways

A shopper can confirm less than the purchase amount with ANCV and pay the balance with another method. In Sessions, the merchant server calls only /sessions for the full purchase amount. Web Drop-in or the Web Component makes all order and partial-payment requests. With Components, the merchant creates Components for the remaining payment methods (2026-12-27, lines 35–40).

In Advanced, the merchant creates an order through /orders, makes partial payments through /payments and takes orderData from the /payments/details response, never from /payments (line 42).

The table marks separate and partial captures available. Despite the checkmark and note marker for multiple partial captures, the text allows only one partial capture per payment. Refunds have a checkmark but no clear accompanying refund note. The table excludes recurring payments, partial and multiple partial refunds, and chargebacks (lines 27–31).

Web offers prebuilt website UI. API only covers custom UI for websites and iOS or Android apps (lines 44–56).

> [!warning] Contradiction
> Conflict persists between the multiple-partial-captures checkmark and the explicit limit of one partial capture per payment. The 2026-12-27 table adds “See note” to that checkmark without changing the limit or clarifying the separate refund note (2026-09-15, lines 27–31 and 2026-12-27, lines 27–31). On 2026-09-15, lines 35–39 required merchants handling partial authorization to use partial payments and always take orderData from /payments/details rather than /payments. On 2026-12-27, lines 35–42 explain how the shopper pays the balance with another method and place the merchant’s orderData instruction under Advanced, alongside /orders and /payments. In Sessions the merchant server sends only /sessions for the full purchase amount. Web Drop-in or the Component handles all order and partial-payment requests. Merchants using Components create the options for paying the balance. The earlier blanket wording should not be read as a requirement for Sessions merchants to manage orderData themselves. The method definition, contracting and settlement roles remain unchanged (both captures, lines 23–25), as do the Web and API-only choices (2026-09-15, lines 41–53 and 2026-12-27, lines 44–56).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This captured [[adyen]] overview describes ANCV (National Agency for Holiday Vouchers) as a French online payment method for holiday vouchers. Adyen says it acts as a gateway; a merchant must contract directly with ANCV, which handles settlement and reporting. The page gives a capability matrix, a partial-authorization rule, and Web/API-only integration routes. It does not establish a particular merchant's enablement or an executed payment. [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Provider roles and scope:** ANCV is described as a prepaid/gift-card method for France and EUR, with an `await` payment flow. Merchants must approach ANCV directly for a contract because Adyen plays the gateway role, while ANCV handles settlement and reporting. Do not infer Adyen settlement or merchant eligibility from this overview (raw lines 23–29).
- **Capabilities and matrix tension:** The table marks recurring, partial refunds, multiple partial refunds and chargebacks unavailable. It marks refunds available with “See note,” but this captured page gives no clear refund note; inspect method-specific guidance before relying on refund behavior. It marks separate captures, partial captures and multiple partial captures available, yet the immediately following prose says **only one partial capture is allowed per payment**. Preserve that conflict rather than treating the multiple-partial-captures checkmark as unconditional support (raw lines 27–31).
- **Partial payments:** ANCV supports partial authorization, where the shopper-authorized amount can be less than the merchant request. The page says merchants **must** use Adyen's partial-payments feature to handle this and **always** use `orderData` from a `/payments/details` response, not `/payments`, for ANCV partial payments (raw lines 33–39). This is an order continuation rule, not a guarantee of full authorization.
- **Integration routes:** Web links to prebuilt UI solutions for a website; API-only links to merchant-built UI for a website, iOS or Android app. These are route choices, not complete implementation instructions (raw lines 41–53).

### Detail locators · 2026-09-15

- Identity, gateway/contract/settlement roles and capability matrix: pinned raw lines 15–31.
- Partial authorization and `orderData` response-source requirement: pinned raw lines 33–39.
- Web and API-only integration choices: pinned raw lines 41–53.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider online payment architecture and method routes.
- [[source-adyen-docs-online-payments-partial-payments]] — provider partial-payment context; use this ANCV source for the method-specific `orderData` rule.

## Raw Sources

- [[raw/adyen/docs/payment-methods/ancv/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/ancv/2026-09-15|ANCV overview, captured 2026-09-15]]
