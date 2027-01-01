<!-- Source URL: https://docs.stripe.com/api/reporting/report_run/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a Report Run

Retrieves the details of an existing Report Run.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createReportingReportRun
POST /v1/reporting/report_runs {"report_type":"balance.summary.1","parameters":{"interval_start":1680000000,"interval_end":1680100000}}

## Request

```curl
curl https://api.stripe.com/v1/reporting/report_runs/{{REPORT_RUN_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "frr_1MrQwrLkdIwHu7ixUov4x2b3",
  "object": "reporting.report_run",
  "created": 1680203749,
  "error": null,
  "livemode": false,
  "parameters": {
    "interval_end": 1680100000,
    "interval_start": 1680000000
  },
  "report_type": "balance.summary.1",
  "result": null,
  "status": "pending",
  "succeeded_at": null
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the specified `ReportRun` object if found, and raises [an error](https://docs.stripe.com/api/reporting/report_run/retrieve.md#errors) otherwise.
