<!-- Source URL: https://docs.stripe.com/api/reserve/hold/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a ReserveHold

Create a ReserveHold on a connected account.

## Request

```curl
curl https://api.stripe.com/v1/reserve/holds \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d amount=1000 \
  -d currency=usd \
  -d "release_schedule[release_after]=1755972386"
```

### Response

```json
{
  "id": "reshold_61SxrUZH1aQJj97WT41Q8rCFhzAUW",
  "object": "reserve.hold",
  "amount": 1000,
  "amount_releasable": 1000,
  "created": 1753380387,
  "created_by": "application",
  "currency": "usd",
  "is_releasable": true,
  "livemode": false,
  "metadata": {},
  "reason": "standalone",
  "release_schedule": {
    "release_after": 1755972386,
    "scheduled_release": 1755993600
  },
  "reserve_plan": null,
  "source_charge": null,
  "source_type": "card"
}
```

## Parameters

- `amount` (integer, required)
  Amount to reserve. A positive integer representing how much to reserve in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to reserve $1.00 or 100 to reserve ¥100, a zero-decimal currency).

- `currency` (enum, required)
  Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md).

- [`release_schedule`](https://docs.stripe.com/api/reserve/hold/create.md?query=release_schedule) (object, required)
  Configure when to release the ReserveHold.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- `source_type` (enum, optional)
  Which source balance type this ReserveHold reserves funds from. One of `bank_account`, `card`, or `fpx`. If not provided, this defaults to `card`.
Possible enum values:
  - `bank_account`
  - `card`
  - `fpx`

## Returns

Returns a ReserveHold object.
