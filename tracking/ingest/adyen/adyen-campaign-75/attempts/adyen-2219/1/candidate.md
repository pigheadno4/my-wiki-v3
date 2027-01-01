---
title: "Terminal API refusal reasons | Adyen Docs"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/error-scenarios/refusal-reasons-pos"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/error-scenarios/refusal-reasons-pos/2026-12-27.md"
  - "adyen/docs/point-of-sale/error-scenarios/refusal-reasons-pos/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, error-condition, refusal-reasons]
---

## Overview

The 2026-12-27 Adyen guide covers declined Terminal API point-of-sale payment requests. POS developers can code against PaymentResponse.Response.ErrorCondition. Adyen advises against coding against refusalReason or message in PaymentResponse.Response.AdditionalResponse. Most reasons derive from acquirer or issuer responses. Some originate on the terminal or mobile device before the payment reaches the acquirer (lines 19–39).

## Key takeaways

On Tap to Pay on iPhone with iOS 26 or later and iOS Mobile SDK 3.24.0 or later, an unsupported card triggers InvalidCard before authorization. The response omits refusalReason. The row marks no retry and the result screen asks the shopper to try another card. Earlier SDK versions return UnavailableService for this case (line 102).

Busy rows mark no retry. For another payment in progress, the POS can use that transaction’s serviceId in an AbortRequest to request cancellation (lines 49–55). Cancel after initial issuer approval also marks no retry (line 61).

After contactless fallback, a timeout waiting for the card warrants a shopper retry or another payment method. Merchant or shopper cancellation and shopper abandonment have separate rows (lines 47, 72, 78, 136). Retry flags vary even within InvalidCard and Refusal. An expired card remains unusable despite the checkmark (lines 99–102, 116–141).

> [!warning] Contradiction
> Conflict in the wiki’s 2026-10-13 summary of the 2026-09-15 capture. It described UnreachableHost as going offline. The 2026-09-15 rows at lines 146–147 and the unchanged 2026-12-27 rows at lines 147–148 describe failure to go online or inability to contact the shopper’s bank. Both mark retry and neither establishes offline processing. The earlier wiki also repeated the broad acquirer or issuer attribution from 2026-09-15 line 21, although lines 92–93 already described terminal failures. The 2026-12-27 guide at line 21 explicitly limits that attribution to most reasons and identifies device rejections before the payment reaches the acquirer. Compared with 2026-09-15 lines 95–101, 2026-12-27 lines 95–102 add an unsupported-card InvalidCard row for Tap to Pay on iPhone with iOS 26 or later and iOS Mobile SDK 3.24.0 or later. The device rejects the card before authorization, omits refusalReason and prompts for another card. The row marks no retry and identifies UnavailableService for earlier SDK versions. Both captures retain the coding guidance at lines 23–39 and the existing retry flags. The added documentation does not establish when device behavior changed.

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs page is a point-of-sale **declined PaymentRequest** reference for Terminal API `PaymentResponse` fields. It explains the stable routing identity Adyen recommends for POS code: `ErrorCondition` gives the error category in the response, while `refusalReason` and `message` provide extra explanation in `Response.AdditionalResponse`. The tables group common refusal examples and a **Retry?** indicator by `ErrorCondition`. See [[adyen]] and [[adyen-terminal-api]].

### Key takeaways · 2026-09-15

- Adyen says refusal reasons are based on acquirer/issuer raw responses, but the merchant POS **can code on `ErrorCondition`** and **should not code on `refusalReason` or `message`**. The linked raw-response page is separate; a raw string is not a universal code or behavioral rule.
- The tables list **Aborted, Busy, Cancel, DeviceOut, InvalidCard, NotAllowed, Refusal, UnreachableHost, and WrongPIN**. Their rows carry different actions. An `ErrorCondition` category alone does not turn every decline into an immediate same-card retry, and a checkmark is the row's retry indication, not a guarantee that the next attempt will succeed.
- **Busy** rows are marked no retry. In the payment-in-progress row, the listed `serviceId` belongs to the other ongoing transaction and can be used for an `AbortRequest` to cancel that in-progress request; do not treat Busy as proof the new request was processed. **Cancel / Approved** is marked no retry even though the issuer had initially approved it, while many other Cancel rows are marked retry.
- The **Refusal** table is mixed: acquirer error, mobile PIN requirement, insufficient balance, and some generic declines carry checkmarks, while AID banned, blocked card, issuer-suspected fraud, PIN-validation-not-possible, and restricted card carry X marks. Some entries instruct changing payment method, contacting a bank or Support, or satisfying a condition; do not collapse these into a blanket retry rule.
- **UnreachableHost** rows describe going offline or inability to contact the issuer and are marked retry; **WrongPIN / Invalid Pin** is also marked retry. These are **decline-response** rows. A missing payment response or uncertain payment outcome requires the separate response-handling/status flow and is not resolved by this table alone.
- The API Explorer link in this snapshot uses `latest`; the source does not lock a Terminal API version or prove a present-day merchant/device environment or actual decline outcome. For exact refusal text, message, row-specific instructions, and qualified examples, follow the raw locators.

### Detail locators · 2026-09-15

- `Terminal API refusal reasons`, lines 15–23: declined-response scope, `ErrorCondition` versus `refusalReason`/`message`, raw origin and code-against distinction.
- `Refusal reasons by error condition`, lines 25–41: common-table framing, nine literal category names, `PaymentResponse.Response` location, AdditionalResponse placement and Support route.
- `ErrorCondition: Aborted`, lines 43–47: contactless-fallback abandonment and retry checkmark.
- `ErrorCondition: Busy`, lines 49–55: payment-in-progress `serviceId`, optional AbortRequest path, and no-retry flags.
- `ErrorCondition: Cancel`, lines 57–86: no-retry Approved cancellation versus retry-marked Cancelled/card-removal/merchant/shopper cancellation rows.
- `ErrorCondition: DeviceOut` / `InvalidCard` / `NotAllowed`, lines 88–109: terminal crash/low-battery, mixed InvalidCard retry flags, and NotAllowed no-retry rows.
- `ErrorCondition: Refusal`, lines 111–140: row-by-row refusal reason, message, context and retry flags; fraud and blocked-card non-retry examples, conditional issuer/card/wallet examples, region-related restricted-card raw-code examples.
- `ErrorCondition: UnreachableHost` / `WrongPIN`, lines 142–153: network/issuer unreachability and invalid-PIN rows with their retry flags.
- `See also`, lines 155–158: raw-response and response-handling links are navigation; this page does not specify missing-result recovery.

### Related · 2026-09-15

- [[adyen]] — provider page.
- [[adyen-terminal-api]] — Terminal API response and POS error concept.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/error-scenarios/refusal-reasons-pos/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/error-scenarios/refusal-reasons-pos/2026-09-15|Terminal API refusal reasons (2026-09-15 snapshot)]]
