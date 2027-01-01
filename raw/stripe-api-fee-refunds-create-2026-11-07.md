<!-- Source URL: https://docs.stripe.com/api/fee_refunds/create -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create an application fee refund

Refunds an application fee that has previously been collected but not yet refunded. Funds will be refunded to the Stripe account from which the fee was originally collected.

You can optionally refund only part of an application fee. You can do so multiple times, until the entire fee has been refunded.

Once entirely refunded, an application fee can’t be refunded again. This method will raise an error when called on an already-refunded application fee, or when trying to refund more money than is left on an application fee.

## Request

```curl
curl -X POST https://api.stripe.com/v1/application_fees/{{APPLICATION_FEE_ID}}/refunds \
  -u "<<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-10-28.endive"
```

### Response

```json
{
  "id": "fr_1MtJRpKbnvuxQXGuM6Ww0D24",
  "object": "fee_refund",
  "amount": 100,
  "balance_transaction": null,
  "created": 1680651573,
  "currency": "usd",
  "fee": "fee_1B73DOKbnvuxQXGuhY8Aw0TN",
  "metadata": {}
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

- `amount` (integer, optional)
  A positive integer, in *the smallest currency unit*, representing how much of this fee to refund. Can refund only up to the remaining unrefunded amount of the fee.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

## Returns

Returns the `Application Fee Refund` object if the refund succeeded. Raises [an error](https://docs.stripe.com/api/fee_refunds/create.md#errors) if the fee has already been refunded, or if an invalid fee identifier was provided.
