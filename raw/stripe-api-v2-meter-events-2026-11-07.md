<!-- Source URL: https://docs.stripe.com/api/v2/meter-events -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Meter Events

## Endpoints

### Create a Meter Event with synchronous validation

- [POST /v2/billing/meter_events](https://docs.stripe.com/api/v2/billing/meter-events/create.md)

Meter events are used to report customer usage of your product or service. Meter events are associated with billing meters, which define the shape of the event’s payload and how those events are aggregated. Meter events are processed asynchronously, so they may not be immediately reflected in aggregates or on upcoming invoices.
