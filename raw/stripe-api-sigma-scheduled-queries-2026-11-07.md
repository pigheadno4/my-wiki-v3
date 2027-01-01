<!-- Source URL: https://docs.stripe.com/api/sigma/scheduled_queries -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Scheduled Queries

## Endpoints

### Retrieve a scheduled query run

- [GET /v1/sigma/scheduled_query_runs/:id](https://docs.stripe.com/api/sigma/scheduled_queries/retrieve.md)

### List all scheduled query runs

- [GET /v1/sigma/scheduled_query_runs](https://docs.stripe.com/api/sigma/scheduled_queries/list.md)

## Events

- `sigma.scheduled_query_run.created`
Occurs whenever a Sigma scheduled query run finishes.

If you have [scheduled a Sigma query](https://docs.stripe.com/sigma/scheduled-queries.md), you’ll receive a `sigma.scheduled_query_run.created` webhook each time the query runs. The webhook contains a `ScheduledQueryRun` object, which you can use to retrieve the query results.
