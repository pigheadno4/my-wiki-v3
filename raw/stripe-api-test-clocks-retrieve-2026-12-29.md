<!-- Source URL: https://docs.stripe.com/api/test_clocks/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a test clock

Retrieves a test clock.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createTestHelpersTestClock
POST /v1/test_helpers/test_clocks {"frozen_time":1577836800}

## Request

```curl
curl https://api.stripe.com/v1/test_helpers/test_clocks/{{TEST_CLOCK_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "clock_1Mr3I22eZvKYlo2Ck0rgMqd7",
  "object": "test_helpers.test_clock",
  "created": 1680112806,
  "deletes_after": 1680717606,
  "frozen_time": 1577836800,
  "livemode": false,
  "name": null,
  "status": "ready"
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the `TestClock` object. Otherwise, this call raises [an error](https://docs.stripe.com/api/errors.md).
