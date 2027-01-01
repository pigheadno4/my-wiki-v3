---
title: "Adyen Make Token Payments"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/tokenization/make-token-payments"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/tokenization/make-token-payments/2026-12-27.md"
  - "adyen/docs/online-payments/tokenization/make-token-payments/2026-09-15.md"
tags: [adyen, tokenization, recurring-payments, card-on-file]
---

## Overview

Adyen’s online payments guide covers reuse of existing tokens. Returning shoppers can initiate eligible one-click payments through /sessions or /payments. Adyen-stored tokens cannot be used for one-click payments with Apple Pay, Google Pay or Samsung Pay. Merchants can still use those tokens for subscriptions and unscheduled card-on-file charges, which require /payments even when /sessions created the token (December 27, lines 33–61).

## Key takeaways

The merchant needs Checkout webservice and Merchant Recurring roles, recurring-capable payment methods, a /payments integration and a Recurring tokens life cycle events subscription (lines 29–38).

For eligible one-click checkout, send shopperReference, shopperInteraction ContAuth and recurringProcessingModel CardOnFile. With /sessions, Drop-in or Component handles the shopper’s selection. With /payments, include shopperReference in /paymentMethods first. API-only integrations display the returned methods themselves (lines 67–79, 479–501).

For subsequent /payments requests, send paymentMethod.storedPaymentMethodId from recurring.token.created (Checkout API v49 or later), the original case-sensitive shopperReference of at least three characters and ContAuth. Merchants use Subscription for regular billing or UnscheduledCardOnFile for irregular charges (lines 493–503, 1047–1063).

For one-click card payments through /payments, skipping CVC requires Support activation. Never store CVC. Some issuers require SCA for ContAuth with CardOnFile when using 3D Secure for PSD2 compliance (lines 79, 502–505). Check AUTHORISATION for the outcome. Merchant-initiated payments also report outcomes in the /payments response (lines 48–57).

> [!info] Documentation changes
> On 2026-09-15, the limitations and one-click sections described the endpoint choices without addressing Apple Pay, Google Pay or Samsung Pay (lines 31–35, 46–59). On 2026-12-27, the guide explicitly excludes Adyen-stored tokens from one-click payments with those wallets while retaining their use for subscriptions and unscheduled card-on-file payments (lines 33, 59–63). The earlier general description establishes neither previous wallet eligibility nor an effective date for the restriction. Both captures require /payments for subsequent merchant-initiated charges and retain the same token, shopper reference and processing-model rules (2026-09-15, lines 52–55, 313–325, 718–727, and 2026-12-27, lines 54–57, 493–505, 1054–1063). December separates SDK examples into latest and earlier version groups, including distinct PHP and .NET ranges, where September showed individual versions (2026-09-15, lines 118–145, and 2026-12-27, lines 144–187, 410–458). The example changes establish no new Checkout API minimum.

## Related

- [[adyen]] · [[adyen-tokenization]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen|Adyen]] guide explains how an online-payments integration can reuse an already-created token for a returning shopper's one-click payment, a subscription charge, or an unscheduled card-on-file charge such as an automatic top-up. Shopper-initiated `CardOnFile` payments can use `/sessions` or `/payments`; merchant-initiated `Subscription` and `UnscheduledCardOnFile` payments use `/payments`. It belongs with [[adyen-tokenization]].

### Key takeaways · 2026-09-15

- The integration needs the Checkout webservice and Merchant Recurring API credential roles, support for recurring payments on the selected payment method, stored shopper details, and a subscription to Recurring tokens life cycle events.
- One-click is shopper-initiated and uses `CardOnFile`. For `/sessions`, send the matching `shopperReference` with `ContAuth` and `CardOnFile`; Drop-in/Component presents and handles the selected stored method. For `/payments`, also send `paymentMethod.storedPaymentMethodId` and the matching shopper reference.
- Subscription and unscheduled card-on-file charges are merchant-initiated. The server sends `/payments` with the stored-payment-method token, matching shopper reference, `ContAuth`, and the corresponding `Subscription` or `UnscheduledCardOnFile` processing model. The guide states that `/sessions` cannot be used to make these subsequent charges.
- Payment outcome evidence comes from the `AUTHORISATION` webhook; for merchant-initiated charges, the `/payments` response is also an outcome route. Example responses and an `Authorised` result do not prove a real transaction succeeded.
- Some issuers can require SCA for `ContAuth` plus `CardOnFile`. For card one-click payments through `/payments`, the CVC is conditional on account setup; the guide explicitly says not to store it because doing so violates PCI compliance rules.
- Before live use, enable Recurring tokens life cycle events in the live Customer Area and complete the tokenization end-to-end testing checklist.

### Detail locators · 2026-09-15

- `Requirements` — integration type, credential roles, lifecycle webhook, `/sessions` limitation, recurring-payment-method setup, and PSD2/SCA preparation.
- `How it works` — definitions and high-level routes for one-click, subscription, and unscheduled card-on-file payments.
- `Make a one-click payment` → `Tab: /sessions` and `Tab: /payments` — server request fields, stored-method presentation, CVC/PCI warning, SCA qualification, versioned examples, and outcome webhook.
- `Make a subscription or unscheduled card-on-file payment` — `/payments` fields, API-version qualification, examples, response fields, and webhook outcome.
- `Test and go live` — testing route, live lifecycle-webhook enablement, and go-live checklist.

### Evidence boundary · 2026-09-15

This is a webpage snapshot fetched 2026-09-15 whose metadata says it was last modified 2023-07-28. Its examples name specific Checkout API and language-library versions and use test endpoints; confirm current API versions, roles, payment-method support, regional/SCA obligations, account configuration, and production eligibility before implementation. The snapshot documents request patterns and expected routes, not current availability or successful authorization, capture, settlement, or funding.

### Related · 2026-09-15

- [[adyen-tokenization]]
- [[adyen]]

## Raw Sources

- [[raw/adyen/docs/online-payments/tokenization/make-token-payments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/tokenization/make-token-payments/2026-09-15|Adyen Docs — Make token payments (2026-09-15)]]
