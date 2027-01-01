<!-- Source URL: https://docs.stripe.com/api/test_clocks/advance -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Advance a test clock

Starts advancing a test clock to a specified time in the future. Advancement is done when status changes to `ready`.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createTestHelpersTestClock
POST /v1/test_helpers/test_clocks {"frozen_time":1577836800}

## Request

```curl
curl https://api.stripe.com/v1/test_helpers/test_clocks/{{TEST_CLOCK_ID}}/advance \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d frozen_time=1680199613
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
  "status": "advancing"
}
```

## Parameters

- `frozen_time` (timestamp, required)
  The time to advance the test clock. Must be after the test clock’s current frozen time. Cannot be more than two intervals in the future from the shortest subscription in this test clock. If the test clock has no subscriptions, subscription schedules or other objects that bill on a recurring interval, it cannot be more than six years (72 months) in the future.

- `id` (string, required)
  Unique identifier for the object.

## Returns

A `TestClock` object with status `advancing` is returned upon success. Otherwise, this call raises [an error](https://docs.stripe.com/api/errors.md).
