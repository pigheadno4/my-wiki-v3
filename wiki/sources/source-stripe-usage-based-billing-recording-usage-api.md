---
title: "Stripe: Record Usage for Billing with the API"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api"
raw_files:
  - "stripe-api-v2-billing-meter-events-create-2026-12-29.md"
  - "stripe-billing-subscriptions-usage-based-recording-usage-api-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-04-22-billing-meter-event-values-validation-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-usage-based-billing-v2-meter-events-api-2026-11-07.md"
  - "stripe-api-v2-billing-meter-event-sessions-create-async-2026-11-07.md"
  - "stripe-api-v2-billing-meter-events-create-2026-11-07.md"
  - "stripe-api-v2-billing-meter-events-object-2026-11-07.md"
  - "stripe-api-billing-meter-event-create-2026-11-07.md"
  - "stripe-billing-subscriptions-usage-based-recording-usage-api-2026-11-07.md"
  - "stripe-usage-based-billing-recording-usage-api-2025.md"
tags: [stripe, billing, usage-based, meters, ingestion, api, rate-limits, webhooks]
---

## December 29, 2026 · Create a Meter Event with synchronous validation

The December 29 v2 Create reference describes the usage value as a number, replacing the earlier positive-integer wording. Stripe validates each Meter Event synchronously and processes it asynchronously, so the returned object does not establish aggregation or invoice inclusion.

- Submit `POST /v2/billing/meter_events` against an existing active meter. Supply its `event_name` and a `payload` with the configured customer and value keys, which default to `stripe_customer_id` and `value`.
- Stripe generates an omitted `identifier` and enforces uniqueness over a rolling 24 hours. The optional `timestamp` defaults to now and must fall within the past 35 calendar days or up to 5 minutes ahead.
- Live mode supports up to 1,000 events per second. Stripe recommends Meter Event Streams for higher rates. Concurrent submissions for the same customer and meter can return HTTP 409 `too_many_concurrent_requests`.

On November 7, 2026, HTTP 400 `payload_invalid_value` said the value must be a positive integer. On December 29, 2026, it said the value must be a number (both captures, line 68). The revised wording removes the explicit positive-integer restriction from the error description. It does not establish a runtime change or specify which decimal or negative values Stripe accepts. The example `Stripe-Version` changed from `2026-10-28.endive` to `2026-12-16.endive` (both, line 14). The payload link moved from usage-recording overrides to meter configuration attributes without changing the required keys or defaults (both, lines 45–49). Validation timing, processing, live throughput and concurrency restrictions remained unchanged (both, lines 7 and 71).

Evidence — [[raw/stripe-api-v2-billing-meter-events-create-2026-12-29|Create a Meter Event with synchronous validation, December 29]] · December 29, 2026, lines 5–7 for validation and throughput, 9–41 for the example request and response, 43–59 for parameters and return type, and 61–71 for validation and concurrency errors.

## December 29, 2026 · Record usage for billing with the API

Configure a Stripe Billing meter before sending customer usage through the API. Stripe processes events asynchronously, so acceptance alone does not establish invoice inclusion.

- Supply the configured event name, customer ID and numeric value. Use idempotency keys to avoid duplicate reporting. Optional timestamps must fall within the past 35 calendar days or up to 5 minutes ahead. Report usage before invoice finalization. Threshold invoices require receipt before creation.
- API v2 streams support up to 10,000 requests per second in live mode only, with up to 100 events per request. Contact sales for up to 200,000 events per second. Create a new Meter Event Session when its 15-minute token expires. Stream requests are excluded from Workbench Logs.

On 2026-11-07 the guide stated 10,000 events per second for live API v2 streams. On 2026-12-29 it stated 10,000 requests per second with up to 100 events per request. Both retained the sales path for up to 200,000 events per second and the 15-minute session token. Only the session creation link changed at line 73 (both captures, lines 69–75). The Python handler example and CLI forwarding instructions also changed (2026-11-07, lines 253–296 and 2026-12-29, lines 253–295).

Evidence — [[raw/stripe-billing-subscriptions-usage-based-recording-usage-api-2026-12-29|Record usage for billing with the API, December 29]] · 2026-12-29, lines 9–39 for reporting and invoice cutoffs, 41–79 for dimension and request limits, 133–142 and 227–307 for thin error events and recovery.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

Stripe's May 5 and November 7, 2026 captures of this API guide explain recording usage for [[stripe]] Billing Meters. Configure a meter first, then send meter events with its configured event name, customer ID and numeric value; timestamp is optional. Events may be sent as they occur or in batches. Processing is asynchronous, so meter summaries and upcoming invoices may lag. See [[stripe-usage-based-billing]].

## Key takeaways

- Create a v1 Meter Event using the API. Both captures advise idempotency keys to avoid duplicate reporting. Separately, each meter event has an identifier that can be supplied or is generated if omitted; the captures do not equate that identifier with the idempotency key. The May capture illustrates Node.js; the November capture illustrates curl. These are dated examples, not SDK requirements.
- Event timestamps must be within the past 35 calendar days and no more than 5 minutes in the future. The 35-day bound governs acceptance, **not invoice inclusion**. Report usage for a subscription service period before its invoice finalizes: Stripe might accept an event after finalization and include it in summaries without updating the finalized invoice or adding the usage to the next invoice. Threshold invoices include only usage Stripe receives before invoice creation; timely receipt alone does not establish inclusion. The linked grace-period guide contains applicable rules and exceptions.
- The payload's numeric usage value accepts decimals, including on invoices. If overall cycle usage is negative, the invoice line item usage quantity is reported as 0. The [[source-stripe-usage-based-billing-recording-usage-api#November 2026 Create a Billing Meter Event with v2 validation|November v2 Create reference]] documents a positive-integer error and leaves v2 decimal acceptance unresolved.
- The November capture states dimension cardinality limits for configured dimension payload key-value combinations: 10,000 per meter in each event-receipt hour and 100 per customer on a meter across events. Previously counted combinations continue to process; newly introduced combinations beyond either limit are invalid and surface in `v1.billing.meter.error_report_triggered` with `meter_event_dimension_count_too_high`. These are separate from request-rate limits.
- For the v1 Meter Event endpoint in live mode, the November capture states 1,000 calls/second **per Stripe account**, separately from the account global rate limit, with one concurrent call per customer per meter. Sandbox Meter Events count toward the global rate limit; connected-account Meter Event calls count toward the basic limit. Connect platform requests using the `Stripe-Account` header have the regular 100 operations/second limit. The May capture additionally said sandbox meter event **stream** calls counted toward the basic limit; the November text does not restate that stream sentence, so this capture pair does not establish a changed stream rule. Stripe suggests pre-aggregation or v2 streams for higher volumes and monitoring `429` responses with exponential backoff.
- API v2 Meter Event Streams are described for live mode only, up to 10,000 events/second, with a contact-sales path for up to 200,000/second. Create a Meter Event Session, use its 15-minute stateless authentication token to send stream events, and refresh the session on token expiry. Stream requests are excluded from the Workbench Logs tab. The May example is Node.js and the November example is Ruby. The captures do not establish account-specific access or successful ingestion. The [[source-stripe-usage-based-billing-recording-usage-api#November 2026 Submit Meter Event Stream events|November async endpoint]] uses different throughput units.

- [[raw/stripe-api-v2-meter-event-streams-2026-11-07]] — Meter Event Streams API family and operation map.

- [[raw/stripe-api-v2-meter-event-streams-meter-event-sessions-create-2026-11-07]] — Create a Meter Event Session and retrieve the 15-minute stream authentication token.

- [[raw/stripe-api-v2-meter-event-streams-meter-event-sessions-object-2026-11-07]] — Meter Event Session object, token and expiry fields.

- Invalid asynchronously processed events can produce the thin events `v1.billing.meter.error_report_triggered` and `v1.billing.meter.no_meter_found`. Configure a Thin event destination, retrieve full event details, correct invalid events and resend. The May webhook example is Node.js; the November example is Python.

- [[source-stripe-api-v2-core-events-retrieve#Retrieve a recent Event by ID]] — Retrieve the versioned v2 Event by ID for the separate thin-notification handling flow.

- [[source-stripe-api-v2-core-event-destinations-list]] — Find v2 Event Destinations for thin meter errors. The List operation has its own URL redaction caveat.

### April 2026 preview Billing Meter event value precision

The April 22, 2026 preview rejects Billing Meter Event values with more than 15 significant digits. The synchronous API returns HTTP 400. Stripe reports asynchronous rejection through `v1.billing.meter.error_report_triggered` with `meter_event_value_too_many_digits`. The changelog advises validating values and reducing their precision before submission to avoid precision loss in usage aggregation.

The REST change table adds the code to `reason.error_types[]` on both `v1.billing.meter.error_report_triggered` and `v1.billing.meter.no_meter_found`. The prose identifies the former as the asynchronous precision-rejection event. The latter appears in the enum table, which leaves its trigger for this error unestablished. See [[source-stripe-api-v2-core-events-event-types#Trigger and family locators|meter event trigger and family locators]].

The direct REST upgrade uses `Stripe-Version: 2026-04-22.preview`. The inline event link uses `2026-04-22.dahlia`, and the REST enum links use the preview. The note leaves the significant-digit counting algorithm, synchronous response body, and asynchronous delivery timing unspecified. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### Create a Billing Meter Event API

The separate [November 7, 2026 Create API reference](https://docs.stripe.com/api/billing/meter-event/create) documents `POST /v1/billing/meter_events`, returning a `billing.meter_event`. The required `event_name` matches the configured meter. The required `payload` contains the meter's configured customer and value keys, which default to `stripe_customer_id` and `value` (raw lines 45–53, 63–65).

Stripe generates the event `identifier` when omitted and enforces its uniqueness for a rolling period of **at least 24 hours**. This is the event identifier rule. The separate idempotency-key and cancellation rules have their own scope. The optional Unix `timestamp` defaults to the current timestamp and is limited to the past 35 calendar days or up to five minutes in the future (raw lines 55–61). The cURL example uses API version `2026-10-28.endive` and shows a `livemode: true` event response. The example response illustrates event creation. See the guide above for asynchronous processing and invoice-inclusion qualifications (raw lines 16–43 for the example).

### September 2024 Acacia Meter Event Stream launch

The `2024-09-30.acacia` changelog introduces Meter Event Streams for high-throughput usage reporting. First create a Meter Event Session and obtain its short-lived authentication token. Use that token to submit usage to the stream. The REST Changes table also lists the v2 Meter Event, Meter Event Session, Meter Event Stream and Meter Event Adjustment resources and their respective `create` operations (Changelog raw lines 5–32 and 118–125).

The changelog's What's new section says up to 10,000 events per second to a stream and directs readers to sales for higher limits. Its Impact section separately says the endpoint supports up to 100,000 events per second for a single business. The note does not explain how the single-business figure relates to the stream limit or specify an allocation (Changelog raw lines 7–17).

The November usage recording guide instead states 10,000 events per second in live mode with a contact-sales path up to 200,000. The November asynchronous submission reference states 10,000 requests per second in live mode with up to 100 events per request. Keep these dated statements and their units separate. The batch size establishes no effective conversion or account-specific throughput (November guide raw lines 67–75 and Async reference raw lines 5–7 and 36–39). See the November submission section below for validation, authentication expiry and fixture scope.

Go's Changes entry lists no binding change. The separate Upgrade guidance directs Go users to `v80.0.0` (Changelog raw lines 99–101 and 184–191).

### November 2026 Submit Meter Event Stream events

The [November 7 asynchronous validation reference](https://docs.stripe.com/api/v2/billing/meter-event-sessions/create-async) documents `POST https://meter-events.stripe.com/v2/billing/meter_event_stream`. Authenticate with a bearer token from a Meter Event Session. The `events` array is required and supports up to 100 events per request. Both validation and processing are asynchronous. The Endive fixture returns `{}`; it supplies no confirmation that an individual event passed validation, affected aggregation, or reached an invoice. The error table lists HTTP 401 `billing_meter_event_session_expired`. (Async reference raw lines 5–47.)

> [!warning] Contradiction
> The async endpoint says up to 10,000 **requests per second** in live mode and directs readers to sales for higher rates (async reference raw line 7). The [November usage recording guide](https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api) says up to 10,000 **events per second** in live mode (guide raw lines 67–75). The separate cap of 100 events per request (async reference raw lines 36–39) does not reconcile the different units or establish effective throughput.

### November 2026 Create a Billing Meter Event with v2 validation

The [November 7 v2 Create reference](https://docs.stripe.com/api/v2/billing/meter-events/create) documents `POST /v2/billing/meter_events`. Validation is synchronous and processing is asynchronous. Stripe states up to 1,000 events per second in live mode and recommends streams for higher rates. The Endive cURL example uses a bearer secret-key placeholder and returns a non-live Meter Event. A returned object does not establish completed aggregation or invoice inclusion. (v2 Create raw lines 5–41 and 57–59.)

The required `event_name` matches the meter, and the required `payload` uses its configured customer and value keys (defaults `stripe_customer_id` and `value`). If omitted, `identifier` is generated and uniqueness is enforced within a rolling 24-hour period. The identifier rule is separate from request idempotency. An omitted `timestamp` defaults to now; a supplied event time must be within the past 35 calendar days or up to five minutes ahead. (v2 Create raw lines 43–55.)

| HTTP status | Documented errors |
| --- | --- |
| 400 | `archived_meter` (an active meter is required), `duplicate_meter_event`, `no_meter`, `payload_invalid_value`, `payload_no_customer_defined`, `payload_no_value_defined` |
| 409 | `too_many_concurrent_requests` for concurrent events for the same customer and meter |

> [!warning] Contradiction
> The v2 Create reference says the value must be a positive integer in the `payload_invalid_value` error (v2 Create raw lines 61–71). The [November usage recording guide](https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-api) says the numerical usage value accepts decimals in its recording guidance (guide raw lines 37–39). The sources leave the applicability of the guide's decimal statement to this v2 endpoint unresolved.

- [[raw/stripe-api-v2-meter-events-2026-11-07]] — The v2 Meter Events family and its synchronous operation route. Stream submission has a separate endpoint.

### November 2026 v2 Meter Event object

The [November 7 v2 object reference](https://docs.stripe.com/api/v2/billing/meter-events/object) defines `v2.billing.meter_event`. The `created` timestamp records when Stripe created the object. The event `timestamp` is the usage time and defaults to the current timestamp if omitted. The event time is constrained to the past 35 calendar days or up to five minutes ahead. The non-live fixture shows separate ISO-style timestamp strings and a string usage value. These example fields supply no evidence of aggregation or inclusion on an invoice. (v2 object raw lines 9–22, 24–30 and 44–45.)

The `event_name` matches the meter. The payload contains its configured customer and value keys, which default to `stripe_customer_id` and `value`. Stripe generates an omitted event `identifier`. The v2 object reference says it enforces uniqueness within a rolling 24-hour period. The v1 Create reference above uses “at least 24 hours” for its separate endpoint. (v2 object raw lines 32–42.)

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

- [[raw/stripe-api-v2-billing-meter-events-create-2026-12-29|December 29, 2026 · Create a Meter Event with synchronous validation]]

- [[raw/stripe-billing-subscriptions-usage-based-recording-usage-api-2026-12-29|December 29, 2026 · Record usage for billing with the API]]

- [[raw/stripe-changelog-dahlia-2026-04-22-billing-meter-event-values-validation-2026-11-07|April 2026 preview Billing Meter event value precision changelog]]
- [[raw/stripe-changelog-acacia-2024-09-30-usage-based-billing-v2-meter-events-api-2026-11-07|Meter Event Stream launch and dated throughput, API 2024-09-30.acacia]]
- [[raw/stripe-api-v2-billing-meter-event-sessions-create-async-2026-11-07|November 2026 async Meter Event Stream submission reference]]
- [[raw/stripe-api-v2-billing-meter-events-create-2026-11-07|November 2026 Create a Billing Meter Event with synchronous v2 validation]]
- [[raw/stripe-api-v2-billing-meter-events-object-2026-11-07|November 2026 v2 Meter Event object reference]]
- [[raw/stripe-api-billing-meter-event-create-2026-11-07|Create a Billing Meter Event API, 2026-11-07]]
- [[raw/stripe-billing-subscriptions-usage-based-recording-usage-api-2026-11-07|Stripe API recording-usage guide, fetched 2026-11-07]]
- [[raw/stripe-usage-based-billing-recording-usage-api-2025|Stripe API recording-usage guide, fetched 2026-05-05]]
