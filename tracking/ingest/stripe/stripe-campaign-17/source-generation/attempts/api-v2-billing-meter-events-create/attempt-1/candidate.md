---
title: "Stripe: Record Usage for Billing with the API"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api"
raw_files:
  - "stripe-api-v2-billing-meter-events-create-2026-11-07.md"
  - "stripe-api-billing-meter-event-create-2026-11-07.md"
  - "stripe-billing-subscriptions-usage-based-recording-usage-api-2026-11-07.md"
  - "stripe-usage-based-billing-recording-usage-api-2025.md"
tags: [stripe, billing, usage-based, meters, ingestion, api, rate-limits, webhooks]
---

## Overview

Stripe's May 5 and November 7, 2026 captures of this API guide explain recording usage for [[stripe]] Billing Meters. Configure a meter first, then send meter events with its configured event name, customer ID and numeric value; timestamp is optional. Events may be sent as they occur or in batches. Processing is asynchronous, so meter summaries and upcoming invoices may lag. See [[stripe-usage-based-billing]].

## Key takeaways

- Create a v1 Meter Event using the API. Both captures advise idempotency keys to avoid duplicate reporting. Separately, each meter event has an identifier that can be supplied or is generated if omitted; the captures do not equate that identifier with the idempotency key. The May capture illustrates Node.js; the November capture illustrates curl. These are dated examples, not SDK requirements.
- Event timestamps must be within the past 35 calendar days and no more than 5 minutes in the future. The 35-day bound governs acceptance, **not invoice inclusion**. Report usage for a subscription service period before its invoice finalizes: Stripe might accept an event after finalization and include it in summaries without updating the finalized invoice or adding the usage to the next invoice. Threshold invoices include only usage Stripe receives before invoice creation; timely receipt alone does not establish inclusion. The linked grace-period guide contains applicable rules and exceptions.
- The payload's numeric usage value accepts decimals, including on invoices. If overall cycle usage is negative, the invoice line item usage quantity is reported as 0.
- The November capture states dimension cardinality limits for configured dimension payload key-value combinations: 10,000 per meter in each event-receipt hour and 100 per customer on a meter across events. Previously counted combinations continue to process; newly introduced combinations beyond either limit are invalid and surface in `v1.billing.meter.error_report_triggered` with `meter_event_dimension_count_too_high`. These are separate from request-rate limits.
- For the v1 Meter Event endpoint in live mode, the November capture states 1,000 calls/second **per Stripe account**, separately from the account global rate limit, with one concurrent call per customer per meter. Sandbox Meter Events count toward the global rate limit; connected-account Meter Event calls count toward the basic limit. Connect platform requests using the `Stripe-Account` header have the regular 100 operations/second limit. The May capture additionally said sandbox meter event **stream** calls counted toward the basic limit; the November text does not restate that stream sentence, so this capture pair does not establish a changed stream rule. Stripe suggests pre-aggregation or v2 streams for higher volumes and monitoring `429` responses with exponential backoff.
- API v2 Meter Event Streams are described for live mode only, up to 10,000 events/second, with a contact-sales path for up to 200,000/second. Create a Meter Event Session, use its 15-minute stateless authentication token to send stream events, and refresh the session on token expiry. Stream requests are excluded from the Workbench Logs tab. The May example is Node.js and the November example is Ruby. The captures do not establish account-specific access or successful ingestion.
- Invalid asynchronously processed events can produce the thin events `v1.billing.meter.error_report_triggered` and `v1.billing.meter.no_meter_found`. Configure a Thin event destination, retrieve full event details, correct invalid events and resend. The May webhook example is Node.js; the November example is Python.

### Create a Billing Meter Event API

The separate [November 7, 2026 Create API reference](https://docs.stripe.com/api/billing/meter-event/create) documents `POST /v1/billing/meter_events`, returning a `billing.meter_event`. The required `event_name` matches the configured meter. The required `payload` contains the meter's configured customer and value keys, which default to `stripe_customer_id` and `value` (raw lines 45–53, 63–65).

Stripe generates the event `identifier` when omitted and enforces its uniqueness for a rolling period of **at least 24 hours**. This is the event identifier rule. The separate idempotency-key and cancellation rules have their own scope. The optional Unix `timestamp` defaults to the current timestamp and is limited to the past 35 calendar days or up to five minutes in the future (raw lines 55–61). The cURL example uses API version `2026-10-28.endive` and shows a `livemode: true` event response. The example response illustrates event creation. See the guide above for asynchronous processing and invoice-inclusion qualifications (raw lines 16–43 for the example).

### November 2026 Create a Billing Meter Event with v2 validation

The [November 7 v2 Create reference](https://docs.stripe.com/api/v2/billing/meter-events/create) documents `POST /v2/billing/meter_events`. Validation is synchronous and processing is asynchronous. Stripe states up to 1,000 events per second in live mode and recommends streams for higher rates. The Endive cURL example uses a bearer secret-key placeholder and returns a non-live Meter Event. A returned object does not establish completed aggregation or invoice inclusion. (v2 Create raw lines 5–41 and 57–59.)

The required `event_name` matches the meter, and the required `payload` uses its configured customer and value keys (defaults `stripe_customer_id` and `value`). If omitted, `identifier` is generated and uniqueness is enforced within a rolling 24-hour period. The identifier rule is separate from request idempotency. An omitted `timestamp` defaults to now; a supplied event time must be within the past 35 calendar days or up to five minutes ahead. (v2 Create raw lines 43–55.)

| HTTP status | Documented errors |
| --- | --- |
| 400 | `archived_meter` (an active meter is required), `duplicate_meter_event`, `no_meter`, `payload_invalid_value`, `payload_no_customer_defined`, `payload_no_value_defined` |
| 409 | `too_many_concurrent_requests` for concurrent events for the same customer and meter |

> [!warning] Contradiction
> The v2 Create reference says the value must be a positive integer in the `payload_invalid_value` error (v2 Create raw lines 61–71). The [November usage recording guide](https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api) says the numerical usage value accepts decimals in its recording guidance (guide raw lines 37–39). The sources leave the applicability of the guide's decimal statement to this v2 endpoint unresolved.

## Detail locators

- Idempotency and event creation: November raw, "Create meter events" and "Idempotency"; May raw, same sections. Neither same-URL capture establishes that omission of an optional timestamp defaults to now or that the event identifier itself is used for cancellation.
- Separate November Create API reference, raw lines 45–65: required event fields, identifier uniqueness and omitted timestamp default.
- Invoice cutoffs and accepted-event distinction: November raw, "Event timestamps". For broader finalization exceptions, see [[source-stripe-usage-based-billing-configure-grace-period]].
- Dimension limits and over-limit error: November raw, "Dimension cardinality limits".
- Mode, account and concurrency limits: November raw, "Rate limits"; compare May raw, "Rate limits" for the dated sandbox stream sentence.
- API v2 streams and example languages: both raws, "High-throughput ingestion with higher rate limits (API v2)".
- Thin event types, sample payloads, possible `reason.error_types.code` values and handler steps: both raws, "Handle meter event errors". The nine listed codes include customer, dimension, archived meter, timestamp, value and missing-meter errors; `no_meter` is listed only for `v1.billing.meter.no_meter_found`.

## Related

- [[stripe]] — provider context
- [[stripe-usage-based-billing]] — usage-based billing concept and reciprocal source route
- [[source-stripe-usage-based-billing-configure-grace-period]] — invoice finalization rules and exceptions

## Raw Sources

- [[raw/stripe-api-v2-billing-meter-events-create-2026-11-07|November 2026 Create a Billing Meter Event with synchronous v2 validation]]
- [[raw/stripe-api-billing-meter-event-create-2026-11-07|Create a Billing Meter Event API, 2026-11-07]]
- [[raw/stripe-billing-subscriptions-usage-based-recording-usage-api-2026-11-07|Stripe API recording-usage guide, fetched 2026-11-07]]
- [[raw/stripe-usage-based-billing-recording-usage-api-2025|Stripe API recording-usage guide, fetched 2026-05-05]]
