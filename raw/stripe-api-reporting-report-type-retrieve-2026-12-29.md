<!-- Source URL: https://docs.stripe.com/api/reporting/report_type/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a Report Type

Retrieves the details of a Report Type. (Certain report types require a [live-mode API key](https://docs.stripe.com/keys.md#test-live-modes).)

## Request

```curl
curl https://api.stripe.com/v1/reporting/report_types/balance.summary.1 \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "balance.summary.1",
  "object": "reporting.report_type",
  "data_available_end": 1695081600,
  "data_available_start": 1667952000,
  "default_columns": [
    "category",
    "description",
    "net_amount",
    "currency"
  ],
  "livemode": false,
  "name": "Balance summary",
  "updated": 1695109133,
  "version": 1
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the specified `ReportType` object if found, and raises [an error](https://docs.stripe.com/api/reporting/report_type/retrieve.md#errors) otherwise.
