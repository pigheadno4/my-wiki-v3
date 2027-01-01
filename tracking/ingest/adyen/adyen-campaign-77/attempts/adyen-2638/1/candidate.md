---
title: "Adyen Webhooks v1 API Explorer overview"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Webhooks/latest/overview"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Webhooks/latest/overview/2026-12-27.md"
  - "adyen/api-explorer/Webhooks/latest/overview/2026-09-15.md"
tags: [adyen, webhooks, api-explorer, event-catalog]
---

## Overview

The December 27, 2026 API Explorer overview identifies Webhooks v1 and explains that Adyen sends payment status updates, report availability notices and other events you can subscribe to. The General table lists 52 POST webhook paths and their purposes (lines 5–65).

## Key takeaways

POST /DISPUTE_OPENED_WITH_CHARGEBACK describes a dispute opened with a chargeback. POST /NOTIFICATION_OF_CHARGEBACK describes a dispute opening, while POST /CHARGEBACK describes a payment charged back (December 27, lines 23, 27 and 34).

POST /REVERSAL reports the result of a reversal request. Separate entries describe a financial institution rejecting a payout, a refunded amount being reversed and capture settlement being reversed (lines 39, 52, 58 and 63).

The authorisation, capture and refund result entries do not establish success by themselves. The table separately identifies scheme rejection of capture or refund requests and failure of a refund to clear (lines 15, 21–22 and 51–54). It provides no payload schema, acknowledgement requirements or delivery rules (lines 9–65).

> [!info] Documentation changes
> The 2026-09-15 Webhooks v1 General table listed 50 POST paths (lines 14–63). The 2026-12-27 table retains all 50 paths and summaries and adds two (lines 14–65). POST /DISPUTE_OPENED_WITH_CHARGEBACK describes a dispute opened with a chargeback (September lines 26–27, December lines 26–28). POST /REVERSAL describes the result of a reversal request (September lines 56–57, December lines 57–59). The version and subscription description remain unchanged (both captures, lines 5–7). Neither overview supplies payload schemas or examples. The additions establish a broader documented catalog without establishing when delivery began, whether existing events are replaced or whether a reversal succeeded.

## Related

- [[adyen]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

The 2026-09-15 snapshot of Adyen's **Webhooks v1** API Explorer overview says Adyen uses webhooks for payment-status updates, newly available reports, and other subscribed events. Its General table is a catalog of `POST` event routes and one-line purposes, including authorisation, capture, refunds, disputes, payouts, orders, recurring contracts and reports. This page does not define an individual event payload or receiver response contract.

### Key takeaways · 2026-09-15

- The table labels `/AUTHORISATION` as the result of an authorisation request, `/CAPTURE` as the result of a capture request, and `/REFUND` as the result of a refund request. These are incoming webhook reference routes in this catalog, not merchant API operations to execute. See the exact event references for their fields and outcome qualifications.
- Failure and reversal have separate labels: `/CAPTURE_FAILED` is a capture request failed due to scheme rejection; `/REFUND_FAILED` and `/REFUND_NOT_CLEARED` are distinct refund failures; `/SETTLED_REVERSED`, `/REFUNDED_REVERSED`, and `/PAIDOUT_REVERSED` are listed separately. Do not treat these labels as equivalent to the other result routes, or infer success from a route name alone.
- The overview supplies no field requiredness, event-code envelope, resource/reference identifier schema, request body, response body, acknowledgement status, timing, delivery order, retry, deduplication or signature rule. The `latest` URL is the captured v1 snapshot label, not a promise about later versions or current behavior. Receipt of a listed event alone does not establish capture, settlement, payout bank receipt or another financial finality beyond the particular event's documented meaning.

### Detail locators · 2026-09-15

- Raw lines 5–7: v1 heading and subscription/purpose statement.
- Raw lines 9–24: General table, authorisation through chargeback reversal.
- Raw lines 25–48: debit, dispute, fraud, order, payout and pre-arbitration labels.
- Raw lines 49–63: recurring, refund, report, scheme arbitration, settlement reversal and technical cancellation labels.

### Related · 2026-09-15

- [[adyen]] — company route.
- [[adyen-webhooks]] — webhook concepts and family distinctions.

## Raw Sources

- [[raw/adyen/api-explorer/Webhooks/latest/overview/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Webhooks/latest/overview/2026-09-15|Webhooks v1 API Explorer overview, captured 2026-09-15]]
