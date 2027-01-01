---
title: "Adyen Webhooks latest POST /AUTHORISATION"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Webhooks/latest/post/AUTHORISATION"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Webhooks/latest/post/AUTHORISATION/2026-12-27.md"
  - "adyen/api-explorer/Webhooks/latest/post/AUTHORISATION/2026-09-15.md"
tags: [adyen, webhooks, authorisation, payments]
---

## Overview

The 2026-12-27 Adyen Webhooks latest POST /AUTHORISATION reference describes an incoming notification reporting the result of an authorisation request. It links to Payment latest /authorise. The receiver’s HTTP status acknowledges delivery, while the item’s success string reports the payment request outcome (lines 5–7, 27, 65–68).

## Key takeaways

The live string indicates live or test origin. Both live and notificationItems are optional, as is the wrapper’s NotificationRequestItem. Within an item, amount, eventCode, eventDate, merchantAccountCode, merchantReference, pspReference and success are required. merchantReference is your payment reference. pspReference is Adyen’s globally unique 16-character transaction or request reference (2026-12-27, lines 14–25).

Optional operations lists possible follow-ups. CAPTURE and CANCEL concern authorised payments. REFUND indicates that the payment can be refunded. The reference illustrates a captured payment with only REFUND available and a declined payment with a potentially empty list (line 23).

On failure, check optional reason. For success with visa, mc or amex, it contains the authorisation code, last four card digits and expiry date (lines 24–27).

The wiki finds an unresolved discrepancy between the HTTP POST currency and value URL parameters described in the table and the JSON amount object in the example (lines 18, 43–46).

> [!info] Documentation changes
> On 2026-09-15, line 23 marked operations experimental, explicitly warned against basing code on it and said it could be empty or generic. On 2026-12-27, line 23 retains the optional string array, omits that warning and describes CAPTURE, CANCEL and REFUND as possible follow-ups. It gives refund only after capture and a possibly empty list after decline as examples. The changed description establishes no runtime rollout or guarantee of action availability. The event, remaining field definitions, example and HTTP response are unchanged (2026-09-15 and 2026-12-27, lines 5–22, 24–68). The October 31 wiki called merchantReference the merchant’s reference. Both captures say it is your reference for uniquely identifying the payment and separately identify the transaction’s merchant account (2026-09-15 and 2026-12-27, lines 21–22). Neither assigns the reader a merchant role.

## Related

- [[adyen]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 snapshot of the API Explorer Webhooks `latest` POST /AUTHORISATION reference describes an incoming notification for the result of an authorisation request linked to the Classic Payment API `/authorise` reference. It is a webhook event contract, not a merchant call to authorise a payment. See [[adyen]] and [[adyen-webhooks]].

### Key takeaways · 2026-09-15

- The documented request body has optional top-level `live` and `notificationItems` fields. `live` identifies live versus test origin. Within a `NotificationRequestItem`, the table marks `amount`, `eventCode`, `eventDate`, `merchantAccountCode`, `merchantReference`, `pspReference`, and `success` as required; this does not make the optional parent container required. The `AUTHORISATION` event code and the wrapper structure are shown in the example.
- `merchantReference` is the merchant's payment reference; `pspReference` is Adyen's reference for the transaction or request. The page does not list an `originalReference` field. `success` is a string flag for whether the payment request succeeded or failed; on failure, `reason` carries failure information. For successful Visa, Mastercard (`mc`) or Amex notifications, the stated conditional `reason` content includes authorisation code and card details.
- `operations` is optional and explicitly experimental; the reference warns against basing code on it. The example includes tokenization `additionalData`, `ach`, follow-up operations, and a successful flag, but those values are example data, not universal event contents.
- The response section lists `200 Success` and says webhook events are accepted on the basis of HTTP status code. That receiver acceptance is separate from the notification's `success` flag and does not establish capture, settlement, or funds receipt. This page gives no delivery, ordering, retry, deduplication, or signature contract.

### Detail locators · 2026-09-15

- Purpose and linked authorisation request: raw lines 5–7.
- Request-body field requiredness, reference identities, conditional `reason`, and experimental `operations`: raw lines 11–27. The table says HTTP POST notification currency and value are returned as URL parameters; it does not resolve that wording against the JSON amount object shown in the example.
- Example wrapper, `eventCode`, amount, optional values, and string `success`: raw lines 29–64.
- HTTP response acceptance statement: raw lines 65–68.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-webhooks]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/api-explorer/Webhooks/latest/post/AUTHORISATION/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Webhooks/latest/post/AUTHORISATION/2026-09-15|API Explorer AUTHORISATION webhook reference (2026-09-15)]]
