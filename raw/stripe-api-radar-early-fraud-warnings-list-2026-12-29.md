<!-- Source URL: https://docs.stripe.com/api/radar/early_fraud_warnings/list -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# List all early fraud warnings

Returns a list of early fraud warnings.

## Request

```curl
curl -G https://api.stripe.com/v1/radar/early_fraud_warnings \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d limit=3
```

### Response

```json
{
  "object": "list",
  "url": "/v1/radar/early_fraud_warnings",
  "has_more": false,
  "data": [
    {
      "id": "issfr_1NnrwHBw2dPENLoi9lnhV3RQ",
      "object": "radar.early_fraud_warning",
      "actionable": true,
      "charge": "ch_1234",
      "created": 123456789,
      "fraud_type": "misc",
      "livemode": false
    }
  ]
}
```

## Parameters

- `charge` (string, optional)
  Only return early fraud warnings for the charge specified by this charge ID.

- [`created`](https://docs.stripe.com/api/radar/early_fraud_warnings/list.md?query=created) (object | integer, optional)
  Only return early fraud warnings that were created during the given date interval.

- `ending_before` (string, optional)
  A cursor for use in pagination. `ending_before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with `obj_bar`, your subsequent call can include `ending_before=obj_bar` in order to fetch the previous page of the list.

- `limit` (integer, optional)
  A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 10.

- `payment_intent` (string, optional)
  Only return early fraud warnings for charges that were created by the PaymentIntent specified by this PaymentIntent ID.

- `starting_after` (string, optional)
  A cursor for use in pagination. `starting_after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with `obj_foo`, your subsequent call can include `starting_after=obj_foo` in order to fetch the next page of the list.

## Returns

A dictionary with a `data` property that contains an array of up to `limit` EarlyFraudWarnings, starting after EarlyFraudWarnings `starting_after`. Each entry in the array is a separate EarlyFraudWarning object. If no more EarlyFraudWarnings are available, the resulting array will be empty.
