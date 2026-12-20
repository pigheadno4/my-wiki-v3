---
title: "November 2026 List Core Event Destinations API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/event-destinations/list"
raw_files:
  - "stripe-api-v2-core-event-destinations-list-2026-11-07.md"
tags: [stripe, api-v2, event-destinations, webhooks, api-reference]
---

## List destinations and request webhook URLs

`GET /v2/core/event_destinations` lists Event Destinations in `data`. Optional `limit` sets the page size and `page` selects a page. `next_page_url` and `previous_page_url` are null at their respective boundaries. The optional `webhook_endpoint.url` entry in `include` requests the normally redacted URL. (List raw lines 5–16 and 58–83.)

> [!warning] Contradiction
> List documents including the URL, and its Endive request passes `include[0]=webhook_endpoint.url`; the disabled non-live destination example still shows `webhook_endpoint.url=null`. The [November Retrieve capture](https://docs.stripe.com/api/v2/core/event-destinations/retrieve) has the same documented selector and illustrates the same null URL despite asking for it. Neither fixture explains the null or establishes whether disabled status affects visibility. Both show a null signing secret, which is a separate field and is not requested by the URL selector. See Create for secret access. (List raw lines 14–15, 35–50 and 60–64. Retrieve raw lines 14–15, 33–48 and 54–58.)

- [[raw/stripe-api-v2-core-event-destinations-retrieve-2026-11-07]] — Retrieve an Event Destination. Its example also leaves the requested webhook URL null.

- [[source-stripe-api-v2-overview#March 2025 Basil v2 Events and Event Destinations pagination]] — 2025-03-31.basil reference. Historical page token removal on two v2 List endpoints and later parameter discrepancy.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-event-destinations#Lifecycle operations|Core Event Destination operations]]
- [[source-stripe-api-v2-core-event-destinations-object|Core Event Destination Object]]
- [[source-stripe-api-v2-core-event-destinations-create#Request the signing secret at creation|Signing secret and URL selectors at creation]]
- [[source-stripe-api-includable-response-values|API v2 include-dependent response values]]
- [[source-stripe-usage-based-billing-recording-usage-api|Billing Meter thin event guidance]]

## Related raw API references

- [[raw/stripe-api-v2-core-event-destinations-retrieve-2026-11-07|November Core Event Destination Retrieve reference]]

## Raw Sources

- [[raw/stripe-api-v2-core-event-destinations-list-2026-11-07|November 2026 List Core Event Destinations reference]]
