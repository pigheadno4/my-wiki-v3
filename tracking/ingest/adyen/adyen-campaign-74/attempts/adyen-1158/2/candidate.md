---
title: "Gift cards Android Drop-in integration"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/gift-cards/android-drop-in"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/gift-cards/android-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/gift-cards/android-drop-in/2026-09-15.md"
tags: [adyen, gift-cards, android, drop-in, sessions, advanced]
---

## Overview

The 2026-12-27 guide covers gift cards in existing Android Drop-in Sessions or Advanced integrations, minimum version 5.0.0. Add gift cards in Customer Area first. Neither flow needs extra gift-card fields in its base request or extra Drop-in configuration (lines 19–59).

## Key takeaways

For Sessions, your server sends only POST /sessions for the full purchase amount. Drop-in checks the gift card balance. If both balance and transaction limit cover the purchase, Drop-in pays without creating an order. If either falls short, Drop-in creates a full-amount order, takes the gift-card payment and offers other methods for the remainder (lines 63, 116–134, 144–160).

Once authorizations cover the full order, ORDER_CLOSED with success true permits fulfillment before capture. If the shopper cancels the gift-card payment in Drop-in, Drop-in cancels the order. An unpaid remainder causes expiry. In either case, Adyen schedules cancellation or refund of partial payments and sends ORDER_CLOSED with success false, without separate reversal webhooks per payment (lines 136, 169–174).

For Advanced partial payments, implement DropInService callbacks for server-side balance checks, order creation and cancellation. Their defaults throw exceptions. Make partial payments against the order (lines 65–73).

Choose test card numbers by provider. The simulator uses one amount-ending table. Check status in test Customer Area (lines 83–104). Live setup requires provider onboarding, variant setup and Support contact (lines 106–112).

> [!info] Documentation changes
> The 2026-09-15 guide went from base configuration to creating a Sessions checkout session or launching Advanced Drop-in without describing partial payments (lines 41–67, 69–104). The 2026-12-27 guide adds Drop-in-managed Sessions partial payments and required Advanced callbacks whose defaults throw exceptions (lines 61–73). It explains the Sessions balance and transaction-limit checks, fulfillment on successful order closure and scheduled reversals after cancellation or expiry (lines 114–174). The minimum version, Customer Area prerequisite, base request and configuration guidance, and next steps remain unchanged (2026-09-15 lines 19–67 and 2026-12-27 lines 19–59, 75–81). The earlier summary of the 2026-09-15 guide incorrectly described simulator amount endings as provider-dependent. Both captures make the choice of test card numbers provider-dependent and give one amount-ending table without provider-specific mappings. Both direct merchants to check test status in test Customer Area (2026-09-15 lines 73–90 and 2026-12-27 lines 87–104). Live onboarding, variant and Support instructions also remain unchanged (2026-09-15 lines 92–98 and 2026-12-27 lines 106–112). The added documentation does not establish when the SDK first supported these flows.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured Adyen guide adds gift cards to an **existing Android Drop-in integration using version 5.0.0 or later**. It separates Sessions and Advanced server-side flows. Its short add-on instructions do not establish a complete gift-card balance, order, callback or partial-payment implementation; follow the underlying Android Drop-in flow and the [[source-adyen-docs-payment-methods-gift-cards|gift-card overview]] for those subjects. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- **Version and setup:** this page explicitly applies to v5.0.0, released October 2023, and directs earlier SDK versions to a separate guide. Both Sessions and Advanced tabs require an existing Android Drop-in integration on at least v5.0.0 and adding gift cards in Customer Area before beginning (raw lines 19–39). The earlier-version guide is navigation, not evidence for this version's behavior.
- **Flow-specific add-on:** for Sessions, the page says gift cards need no *additional* fields in the `/sessions` request and no additional Drop-in configuration. For Advanced, it says the same for `/payments` and Drop-in configuration. These statements are scoped to gift-card additions to the existing flow; the base requests and setup remain necessary. After configuration, the Sessions tab routes to creating the checkout session, whereas Advanced routes to launching and showing Drop-in (raw lines 41–67).
- **Payment-flow boundary:** this page does not specify gift-card balance checks, `/orders` partial-payment routing, result callbacks or webhook behavior. The method overview says insufficient card balance can lead to a partial payment with another method and that added steps depend on integration. Use the relevant base Android Drop-in flow and partial-payments guide for implementation detail; do not transfer Web or API-only gift-card steps to Android from this short add-on (this raw lines 23–67; [[source-adyen-docs-payment-methods-gift-cards]] raw lines 23–27).
- **Testing versus live:** the test path uses provider-dependent test card numbers and an Adyen simulator, with amount-ending examples for Authorised, Refused and Error, including `Invalid Pin` and `Pin tries exceeded` as simulated *refusalReason* labels. Those labels are not sample credential fields. Check test status in test Customer Area. For live use, the page directs provider onboarding, adding the variant in live Customer Area and contacting Support to add the card there; its small-amount real-card test suggestion presupposes that live setup. A simulator outcome does not prove live eligibility or payment success (raw lines 69–98).

### Detail locators · 2026-09-15

- Scope, October 2023 v5 release and earlier-version route: raw lines 15–21.
- Sessions/Advanced prerequisites and Customer Area setup: raw lines 23–39.
- Flow-specific request and configuration statements, then session/launch routing: raw lines 41–67.
- Provider-dependent simulator amount endings, refusal labels and test status: raw lines 69–90.
- Live provider, variant and Support steps: raw lines 92–98.
- General partial-payment and provider context: [[source-adyen-docs-payment-methods-gift-cards]] with its own pinned raw lines 19–27; this entry's raw_files remains child-only.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-gift-cards]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/gift-cards/android-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/gift-cards/android-drop-in/2026-09-15|Gift cards Android Drop-in guide, captured 2026-09-15]]
