<!-- Source URL: https://docs.stripe.com/api/tax/calculations/line_items -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a Calculation's line items

Retrieves the line items of a tax calculation as a collection, if the calculation hasn’t expired.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createTaxCalculation
POST /v1/tax/calculations {"currency":"usd","customer_details":{"address":{"line1":"920 5th Ave","city":"Seattle","state":"WA","postal_code":"98104","country":"US"},"address_source":"shipping"},"line_items":[{"amount":1499,"tax_code":"txcd_10000000","reference":"Music Streaming Coupon"}],"shipping_cost":{"amount":300},"expand":["line_items"]}

## Request

```curl
curl -G https://api.stripe.com/v1/tax/calculations/{{CALCULATION_ID}}/line_items \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d limit=3
```

### Response

```json
{
  "object": "list",
  "url": "/v1/tax/calculations/taxcalc_1NpJD42eZvKYlo2CUti522cz/line_items",
  "has_more": false,
  "data": [
    {
      "id": "tax_li_OcYJb5mQOSSSWD",
      "object": "tax.calculation_line_item",
      "amount": 1499,
      "amount_tax": 148,
      "livemode": false,
      "product": null,
      "quantity": 1,
      "reference": "Pepperoni Pizza",
      "tax_behavior": "exclusive",
      "tax_code": "txcd_40060003"
    }
  ]
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

- `ending_before` (string, optional)
  A cursor for use in pagination. `ending_before` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, starting with `obj_bar`, your subsequent call can include `ending_before=obj_bar` in order to fetch the previous page of the list.

  The maximum length is 500 characters.

- `limit` (integer, optional)
  A limit on the number of objects to be returned. Limit can range between 1 and 100, and the default is 10.

- `starting_after` (string, optional)
  A cursor for use in pagination. `starting_after` is an object ID that defines your place in the list. For instance, if you make a list request and receive 100 objects, ending with `obj_foo`, your subsequent call can include `starting_after=obj_foo` in order to fetch the next page of the list.

  The maximum length is 500 characters.

## Returns

A list of Line Item objects if the Tax calculation is found. Otherwise returns a ‘not found’ error.
