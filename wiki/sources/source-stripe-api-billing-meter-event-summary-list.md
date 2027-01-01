---
title: "Stripe API: List Billing Meter Event Summaries"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/billing/meter-event-summary/list"
raw_files:
  - "stripe-api-billing-meter-event-summary-list-2026-11-07.md"
tags: [stripe, billing, usage-based, meters, meter-event-summaries]
---

## Overview

The November 7, 2026 [[stripe]] List reference documents `GET /v1/billing/meters/:id/event_summaries`, which returns usage summaries for a specified meter and customer. The separate Billing Meter Event Summaries overview says aggregation is asynchronous and summaries are eventually consistent (overview raw lines 13–15). See [[stripe-usage-based-billing#Core Objects|Meter event summaries]] and [[source-stripe-usage-based-billing-payg|Stripe's pay-as-you-go guide]] for workflow context.

## Query window

- Supply the meter ID, `customer`, and minute-aligned `start_time` and `end_time`. The List query defines the start as inclusive and the end as exclusive (List raw lines 58–70).
- With `value_grouping_window=hour`, both timestamps must align to hour boundaries. With `day`, both must align to 00:00 UTC. The reference describes a single summary for the supplied range when grouping is omitted (List raw lines 81–88).
- The sample setup calls Customer Create. The secret-key cURL example queries hourly summaries with `Stripe-Version: 2026-10-28.endive`, and shows test-mode summary objects. See List raw lines 9–56 for the setup, request and example response and lines 72–79 for pagination.

**December 29, 2026 update.** The revised object reference includes the start and excludes the end of the returned aggregation window, resolving the November wording conflict. It does not establish a runtime change. See [[source-stripe-api-billing-meter-event-summary-object#December 29, 2026 · The Billing Meter Event Summary object|The Billing Meter Event Summary object]].

> [!note] November wording before the December clarification
> The November Billing Meter Event Summary object reference describes `end_time` as inclusive in `aggregated_value` and exclusive in the `end_time` attribute (object raw lines 29–33). The exclusive end documented for the List query does not settle the conflicting descriptions of returned summary aggregation.

- [[source-stripe-billing-subscriptions-usage-based-analytics]] — Separate analytical Meter Usage Analytics query guide.

- [[source-stripe-data-query-billing-data#Usage meters and invalid events]] — The Sigma and Data Pipeline guide describes a separate hourly meter-event summary table.

## Raw Sources

- [[raw/stripe-api-billing-meter-event-summary-list-2026-11-07|List Billing Meter Event Summaries API, 2026-11-07]]
- [[raw/stripe-api-billing-meter-event-summary-object-2026-11-07|Billing Meter Event Summary object reference, 2026-11-07]]
- [[raw/stripe-api-billing-meter-event-summary-2026-11-07|Billing Meter Event Summaries overview, 2026-11-07]]
