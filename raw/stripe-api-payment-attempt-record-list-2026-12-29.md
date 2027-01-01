<!-- Source URL: https://docs.stripe.com/api/payment-attempt-record/list -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# List Payment Attempt Records

List all the Payment Attempt Records attached to the specified Payment Record.

## Request

```curl
curl -G https://api.stripe.com/v1/payment_attempt_records \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d payment_record=pr_5RV730PrHyAEi
```

### Response

```json
{
  "object": "list",
  "url": "/v1/payment_attempt_records",
  "has_more": false,
  "data": [
    {
      "id": "par_4sdDKj23235s",
      "object": "payment_attempt_record",
      "amount_canceled": {
        "currency": "usd",
        "value": 0
      },
      "amount_failed": {
        "currency": "usd",
        "value": 0
      },
      "amount_guaranteed": {
        "currency": "usd",
        "value": 0
      },
      "amount_refunded": {
        "currency": "usd",
        "value": 0
      },
      "amount_requested": {
        "currency": "usd",
        "value": 1000
      },
      "created": 1730211363,
      "customer_details": null,
      "customer_presence": "on_session",
      "description": "computer software",
      "livemode": true,
      "metadata": {},
      "payment_method_details": {
        "billing_details": null,
        "custom": {
          "display_name": "newpay",
          "type": "custom"
        },
        "payment_method": null,
        "type": "custom"
      },
      "payment_record": "pr_5RV730PrHyAEi",
      "processor_details": {
        "type": "custom",
        "custom": {
          "payment_reference": "npp2358872734k"
        }
      },
      "shipping_details": null
    }
  ]
}
```

## Parameters

- `payment_record` (string, required)
  The ID of the Payment Record.

- `limit` (integer, optional)
  A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 10.

- `starting_after` (string, optional)
  A cursor for use in pagination. `starting_after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with `obj_foo`, your subsequent call can include `starting_after=obj_foo` in order to fetch the next page of the list.

## Returns

A dictionary with a data property that contains an array of Payment Attempt Records.
