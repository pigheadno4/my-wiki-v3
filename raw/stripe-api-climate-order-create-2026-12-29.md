<!-- Source URL: https://docs.stripe.com/api/climate/order/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create an order

Creates a Climate order object for a given Climate product. The order will be processed immediately after creation and payment will be deducted your Stripe balance.

## Request

```curl
curl https://api.stripe.com/v1/climate/orders \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "metric_tons=0.01" \
  -d product=climsku_frontier_offtake_portfolio_2027
```

### Response

```json
{
  "id": "climorder_1aTnU0B63jkB3XAQKUbA5yyl",
  "object": "climate.order",
  "amount_fees": 17,
  "amount_subtotal": 550,
  "amount_total": 567,
  "beneficiary": {
    "public_name": "{{YOUR_BUSINESS_NAME}}"
  },
  "canceled_at": null,
  "cancellation_reason": null,
  "certificate": null,
  "confirmed_at": 1881439205,
  "created": 1881439205,
  "currency": "usd",
  "delayed_at": null,
  "delivered_at": null,
  "delivery_details": [],
  "expected_delivery_year": 2027,
  "livemode": false,
  "metadata": {},
  "metric_tons": "0.01",
  "product": "climsku_frontier_offtake_portfolio_2027",
  "product_substituted_at": null,
  "status": "confirmed"
}
```

## Parameters

- `product` (string, required)
  Unique identifier of the Climate product.

- `amount` (integer, optional)
  Requested amount of carbon removal to purchase, in the order currency’s smallest unit (for example, 1000 for 10.00 USD), including fees. Stripe orders the largest quantity that fits within this amount, so the order’s total can differ from it slightly because of currency rounding. Either this or `metric_tons` must be specified.

- [`beneficiary`](https://docs.stripe.com/api/climate/order/create.md?query=beneficiary) (object, optional)
  Publicly sharable reference for the end beneficiary of carbon removal. Assumed to be the Stripe account if not set.

- `currency` (string, optional)
  Request currency for the order as a three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a supported [settlement currency for your account](https://docs.stripe.com/currencies.md). If omitted, the account’s default currency will be used.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- `metric_tons` (decimal string, optional)
  Requested number of tons for the order. Either this or `amount` must be specified.

## Returns

The new Climate order object.
