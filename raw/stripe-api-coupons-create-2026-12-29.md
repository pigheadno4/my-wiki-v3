<!-- Source URL: https://docs.stripe.com/api/coupons/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a coupon

You can create coupons easily via the [coupon management](https://dashboard.stripe.com/coupons) page of the Stripe dashboard. Coupon creation is also accessible via the API if you need to create coupons on the fly.

A coupon has either a `percent_off` or an `amount_off` and `currency`. If you set an `amount_off`, that amount will be subtracted from any invoice’s subtotal. For example, an invoice with a subtotal of 100 USD will have a final total of 0 USD if a coupon with an `amount_off` of 20000 is applied to it and an invoice with a subtotal of 300 USD will have a final total of 100 USD if a coupon with an `amount_off` of 20000 is applied to it.

## Request

```curl
curl https://api.stripe.com/v1/coupons \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d duration=forever \
  -d "percent_off=25.5"
```

### Response

```json
{
  "id": "jMT0WJUD",
  "object": "coupon",
  "amount_off": null,
  "created": 1678037688,
  "currency": null,
  "duration": "forever",
  "livemode": false,
  "max_redemptions": null,
  "metadata": {},
  "name": null,
  "percent_off": 25.5,
  "redeem_by": null,
  "times_redeemed": 0,
  "valid": true
}
```

## Parameters

- `amount_off` (integer, optional)
  A positive integer representing the amount to subtract from an invoice total (required if `percent_off` is not passed).

- [`applies_to`](https://docs.stripe.com/api/coupons/create.md?query=applies_to) (object, optional)
  A hash containing directions for what this Coupon will apply discounts to.

- `currency` (enum, optional)
  Three-letter [ISO code for the currency](https://docs.stripe.com/currencies.md) of the `amount_off` parameter (required if `amount_off` is passed).

- [`currency_options`](https://docs.stripe.com/api/coupons/create.md?query=currency_options) (map, optional)
  Coupons defined in each available currency option (only supported if `amount_off` is passed). Each key must be a three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html) and a [supported currency](https://docs.stripe.com/currencies.md).

- [`custom`](https://docs.stripe.com/api/coupons/create.md?query=custom) (object, optional)
  The custom coupon calculation configuration.

- `duration` (enum, optional)
  Specifies how long the discount will be in effect if used on a subscription. Defaults to `once`.
Possible enum values:
  - `forever`
    Applies to all charges from a subscription with this coupon applied.

  - `once`
    Applies to the first charge from a subscription with this coupon applied.

  - `repeating`
    Applies to charges in the first `duration_in_months` months from a subscription with this coupon applied.

- `duration_in_months` (integer, optional)
  Required only if `duration` is `repeating`, in which case it must be a positive integer that specifies the number of months the discount will be in effect.

- `id` (string, optional)
  Unique string of your choice that will be used to identify this coupon when applying it to a customer. If you don’t want to specify a particular code, you can leave the ID blank and we’ll generate a random code for you.

- `max_redemptions` (integer, optional)
  A positive integer specifying the number of times the coupon can be redeemed before it’s no longer valid. For example, you might have a 50% off coupon that the first 20 readers of your blog can use.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- `name` (string, optional)
  Name of the coupon displayed to customers on, for instance invoices, or receipts. By default the `id` is shown if `name` is not set.

  The maximum length is 40 characters.

- `percent_off` (number, optional)
  A positive float larger than 0, and smaller or equal to 100, that represents the discount the coupon will apply (required if `amount_off` is not passed).

- `redeem_by` (timestamp, optional)
  Unix timestamp specifying the last time at which the coupon can be redeemed (cannot be set to more than 5 years in the future). After the redeem_by date, the coupon can no longer be applied to new customers.

- `type` (string, value is "custom", optional)
  The coupon calculation type. Must be `custom` when `custom` is provided.

## Returns

Returns the coupon object.
