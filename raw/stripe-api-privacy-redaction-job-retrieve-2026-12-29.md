<!-- Source URL: https://docs.stripe.com/api/privacy/redaction-job/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a redaction job

Retrieves the details of a previously created redaction job.

## Request

```curl
curl https://api.stripe.com/v1/privacy/redaction_jobs/prj_123 \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "prj_123",
  "object": "privacy.redaction_job",
  "created": 1234567890,
  "livemode": true,
  "status": "ready",
  "validation_behavior": "error"
}
```

## Parameters

- `id` (string, required)
  RedactionJob object identifier

## Returns

Returns the RedactionJob object.
