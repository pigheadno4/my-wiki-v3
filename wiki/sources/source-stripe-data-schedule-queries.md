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

The November 7 [[stripe]] guide schedules a query through **Schedule** in the Sigma Dashboard editor. Name the query and choose daily, weekly or monthly. Queries run after the period’s data has been processed. Results are usually available by 2 p.m. UTC for the preceding day, by 2 p.m. UTC Monday for the preceding week, and by 2 p.m. UTC on the first of the month for the preceding month. The guide gives 12:00 a.m. UTC as the daily and monthly period end and Sunday at 12:00 a.m. UTC as the weekly period end (raw lines 9–24).

### Subscribers and schedule management

The creator receives email by default and can add team members by email address. Notification includes the query name, date and CSV download link. Recipients can unsubscribe, and subscribers can be added or removed by editing the schedule. Open **Queries → Scheduled** to edit or delete schedules. The timeline shows both the next run date and the data processing date (raw lines 26–40).

### Webhook results

The Dashboard guide describes `sigma.scheduled_query_run.created` for each run. The separate [[source-stripe-api-sigma-scheduled-queries#Completion event|Scheduled Queries API family]] documents that the event occurs when the run finishes. In the live, completed example, `data.object.file.url` points to a CSV result accessed with the live secret API key. The payload also shows `data_load_time`, `result_available_until` and `error: null`. Check the run status and file fields before treating the event as a downloadable result. The example supplies a single retention timestamp (raw lines 42–88).

## Related Pages

- [[stripe-sigma-scheduled-query-runs#Related routes|Sigma Scheduled Query Runs]]
- [[source-stripe-api-sigma-scheduled-queries#Related Pages|Scheduled Query Runs API family]]
- [[source-stripe-api-sigma-scheduled-queries-object|Scheduled Query Run object, status and result fields]]

## Raw Sources

- [[raw/stripe-data-schedule-queries-2026-11-07|November 2026 capture]]
