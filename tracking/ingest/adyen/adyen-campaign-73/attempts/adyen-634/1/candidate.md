---
title: "Adyen Docs: Adjust an authorization with pre-authorization"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/adjust-authorisation/adjust-with-preauth"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/adjust-authorisation/adjust-with-preauth/2026-12-27.md"
  - "adyen/docs/online-payments/adjust-authorisation/adjust-with-preauth/2026-09-15.md"
tags: [adyen, authorization-adjustment, pre-authorization, capture, webhooks, klarna]
---

## Overview

Adyen’s December 27 guide covers online card and Klarna pre-authorization, adjustment and manual capture. The merchant chooses when to pre-authorize and calculates each adjustment. Eligibility depends on payment method, merchant category code, issuer acceptance and acquisition by Adyen (lines 28–53).

## Key takeaways

For cards, specify additionalData.authorisationType as PreAuth. Enable manual capture per request or account-wide, which affects all payments. POST the new total in minor units to /payments/{paymentPspReference}/amountUpdates using the original payment reference. Asynchronous results arrive through AUTHORISATION_ADJUSTMENT. Synchronous adjustment requires Support enablement and the latest adjustAuthorisationData blob. Authorised confirms the new amount (lines 51–61, 481–484, 502–516, 823–865, 1171–1197).

Card adjustments cannot authorize zero. After 50 adjustments, further requests are declined, but capture remains possible up to the last authorized amount. Extension uses the current balance. Issuer refusal ends the original payment (lines 1199–1217).

Finish adjustments before final capture. Support-enabled multiple partial captures allow an adjustment after the first partial capture, subject to issuer limits and fraud risk. Verify capture through webhooks (lines 53, 1219–1237, 1532–1569).

Klarna defaults to pre-authorization and permits only asynchronous adjustments before cancellation, expiry or full capture. Include all line items, including captured or refunded items. The adjusted total cannot fall below the captured amount (lines 1571–1594, 2184–2206).

> [!warning] Contradiction
> Conflict within both captures concerns Klarna reconciliation. The adjustment table identifies the initial reference as the primary merchant reference, while the capture table names the initial pspReference (2026-09-15 lines 1065 and 1564, 2026-12-27 lines 1594 and 2226). Both operations still use the original payment PSP reference in the request path (2026-09-15 lines 1057 and 1556, 2026-12-27 lines 1586 and 2218). The tables leave the primary merchant reference inconsistent.
>
> On 2026-09-15, account configuration appeared under an optional heading, although the text already required manual capture and Support enablement for synchronous adjustment and multiple partial captures (lines 46–56, 122–125). On 2026-12-27, Requirements consolidates these steps and explicitly says that an account without synchronous adjustment enabled receives no initial blob (lines 48–53, 481–484). Payment method, MCC, issuer and acquisition restrictions remain unchanged. The optional per-request manual capture flag allows account-wide configuration (2026-09-15 lines 54–64, 2026-12-27 lines 52–61).
>
> The pre-authorization field links changed from sessions to payments, while both curl examples already use Checkout test v72 /payments (2026-09-15 lines 62–71, 2026-12-27 lines 59–68). December expands the pre-authorization SDK examples and aligns the synchronous examples with Checkout amount updates. September’s Node v22.1.0 example used PaymentAPI.adjustAuthorisation with additionalData.adjustAuthorisationData, while December’s Node v30.0.0 to latest example uses CheckoutAPI.ModificationsApi.updateAuthorisedAmount with top-level adjustAuthorisationData (2026-09-15 lines 556–582, 2026-12-27 lines 1020–1050). Both curl examples already placed the blob at the top level (2026-09-15 lines 479–491, 2026-12-27 lines 873–885). December also separates Klarna’s latest and earlier examples, retaining PHP v29.0.0 alongside v30.0.0 to latest for adjustment and capture (2026-09-15 lines 1162 and 1657, 2026-12-27 lines 1700, 2129, 2328 and 2749). These example changes establish no mandatory migration or new eligibility.

## Related

- [[adyen]] · [[adyen-authorization-adjustment]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen online-payments guide describes how to pre-authorize, adjust and manually capture card payments, plus the distinct asynchronous adjustment path for Klarna. It is a procedural website snapshot collected on 2026-09-15; the exact request fields, response examples and SDK snippets remain in the pinned raw page.

The snapshot does not prove current availability, issuer approval, Merchant Category Code eligibility, account configuration, authorization extension, adjustment success or capture success.

### Key takeaways · 2026-09-15

- The standard card sequence begins with a pre-authorization, uses the original payment PSP reference for later amount-update and capture requests, and manually captures after the final intended adjustment. The merchant must decide when to use the flow and calculate each new amount. When Adyen Support has enabled multiple partial captures, the documented card sequence can instead partially capture and then adjust the authorized amount; the issuer determines how many partial captures are possible and may flag multiple partial captures as fraud risk, causing capture failure.
- A card amount update supplies the new total authorized amount, not merely the increment. Asynchronous adjustment returns a received request state and requires an `AUTHORISATION_ADJUSTMENT` webhook for the result. Synchronous card adjustment requires account enablement and the latest `adjustAuthorisationData` blob for each successive update.
- Capture remains asynchronous and must be confirmed from webhook events. Completing a capture request or receiving its immediate response does not establish that funds were captured.
- For the card flow, adjustment support is limited by payment method, MCC, issuer decision and Adyen acquisition; authorization validity depends on the card scheme. Card adjustment requests cannot use a zero value and are capped at 50 per payment.
- For the card flow, authorization extension uses an amount update equal to the current authorized balance. Adyen recommends the asynchronous path for card extension because Visa and Discover only support asynchronous extension adjustments; issuer refusal ends the initially authorized payment, while a Mastercard amount adjustment also extends validity. The snapshot does not state that these card extension rules or the 50-adjustment cap govern Klarna.
- Klarna is pre-authorized by default and supports only asynchronous authorization adjustment. Its authorization can be adjusted while it has not been cancelled, expired or fully captured; after a partial capture the adjusted total cannot be below the amount already captured. Increasing the authorization triggers another risk assessment or credit lookup; rejection requires a new order while the original authorization remains valid.

### Material boundaries · 2026-09-15

> [!warning] Eligibility and issuer outcome
> The guide limits authorization adjustment to supported payment methods and MCCs, payments acquired by Adyen, and issuer acceptance. Documentation of the flow is not proof that a particular merchant, payment or issuer supports it.

> [!warning] Webhook-authoritative outcomes
> Use the required webhook events to determine asynchronous adjustment and capture outcomes. Immediate request acceptance or a `received` response is not final authorization or capture proof.

> [!warning] Final-capture sequencing and enabled partial captures
> For the normal final-capture sequence, finish all intended adjustments before capture and do not infer adjustability from an unresolved asynchronous capture. A separate card exception exists when Adyen Support has enabled multiple partial captures: the guide permits partial capture followed by authorization adjustment, but the issuer controls how many partial captures are possible and may reject a capture after treating the pattern as fraud risk.

> [!warning] Contradiction: post-partial-capture amount updates
> This guide describes a sequence with an authorization adjustment after the first partial capture when Adyen Support has enabled multiple partial captures (guide raw line 56 and raw lines 1032-1040). The 2026-11-02 Checkout API v72 `POST /payments/{paymentPspReference}/amountUpdates` page says only authorised amounts that have not yet been captured can be updated (endpoint raw line 9). Their overlap is unresolved; this conditional guide sequence does not establish general eligibility to update a captured payment. [[source-adyen-api-explorer-checkout-latest-post-payments-paymentpspreference-amountupdates]]

### Detail locators · 2026-09-15

- Scope, webhook reliance and merchant-owned decision/amount logic: opening guidance, raw lines 26-34.
- Integration, webhook, availability, expiry and Adyen-acquisition requirements: `## Requirements`, raw lines 36-48.
- Synchronous account enablement, manual capture and Support-enabled multiple-partial-capture setup: `## (Optional) Configure your account`, raw lines 50-56.
- Pre-authorization request markers and values retained for adjustment/capture: `## 1. Pre-authorize a payment`, raw lines 58-135.
- Asynchronous and synchronous card amount-update request/response paths: `## 2. Adjust the pre-authorized amount`, raw lines 137-703.
- Card-flow 50-adjustment limit, zero-value restriction and extension behavior: `### Limitations` and `### Extend the authorization`, raw lines 705-723.
- Normal manual final-capture sequencing, request/response and webhook outcome: `## 3. Capture the payment`, raw lines 725-1030.
- Support-enabled multiple partial-capture sequence and issuer/fraud qualification: `### Partial captures`, raw lines 1032-1040.
- Klarna-specific eligibility, amount floor, asynchronous adjustment, risk reassessment and capture path: `## Adjust a Klarna authorization`, raw lines 1042-2043.

### Related · 2026-09-15

- Company: [[adyen]]
- Main concept: [[adyen-authorization-adjustment]]

## Raw Sources

- [[raw/adyen/docs/online-payments/adjust-authorisation/adjust-with-preauth/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/adjust-authorisation/adjust-with-preauth/2026-09-15|Adyen Docs: Adjust an authorization]] - complete collected guide for card and Klarna pre-authorization adjustment and capture
