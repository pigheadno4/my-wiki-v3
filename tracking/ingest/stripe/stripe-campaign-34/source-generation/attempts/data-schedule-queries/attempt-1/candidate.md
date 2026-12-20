---
title: "Stripe — Schedule Sigma queries"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/schedule-queries"
raw_files:
  - "stripe-data-schedule-queries-2026-11-07.md"
tags: [stripe, sigma, scheduled-queries, webhooks]
---

## November 2026 scheduling Stripe Sigma queries

The November 7 [[stripe]] guide schedules a query through **Schedule** in the Sigma Dashboard editor. Name the query and choose daily, weekly or monthly. Execution follows the data processing for the period. The guide describes midnight UTC period boundaries and typical results by 2 p.m. UTC for the preceding day, on the following Monday for the preceding week, and on the first day of the month for the preceding month (raw lines 9–24).

### Subscribers and schedule management

The creator receives email by default and can add team members by email address. Notification includes the query name, date and CSV download link. Recipients can unsubscribe, and subscribers can be added or removed by editing the schedule. Open **Queries → Scheduled** to edit or delete schedules. The timeline shows both the next run date and the data processing date (raw lines 26–40).

### Webhook results

The guide describes `sigma.scheduled_query_run.created` when a scheduled query runs. In the live, completed example, `data.object.file.url` points to a CSV result accessed with the live secret API key. The payload also shows `data_load_time`, `result_available_until` and `error: null`. Check the run status and file fields before treating the event as a downloadable result. The example supplies a single retention timestamp (raw lines 42–88).

## Related Pages

- [[stripe-sigma-scheduled-query-runs#Related routes|Sigma Scheduled Query Runs]]
- [[source-stripe-api-sigma-scheduled-queries#Related Pages|Scheduled Query Runs API family]]
- [[source-stripe-api-sigma-scheduled-queries-object|Scheduled Query Run object, status and result fields]]

## Raw Sources

- [[raw/stripe-data-schedule-queries-2026-11-07|November 2026 capture]]
