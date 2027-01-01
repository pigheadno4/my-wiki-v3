<!-- Source URL: https://docs.stripe.com/api/tax/transactions/create_reversal -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a reversal Transaction

Partially or fully reverses a previously created `Transaction`.

## Request

```curl
curl https://api.stripe.com/v1/tax/transactions/create_reversal \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d mode=partial \
  -d original_transaction={{TRANSACTION_ID}} \
  -d reference=myOrder_123-refund_1 \
  -d "line_items[0][amount]=-1499" \
  -d "line_items[0][amount_tax]=-148" \
  -d "line_items[0][original_line_item]=tax_li_ONDxh8JZw14sP8" \
  -d "line_items[0][reference]=refund of Pepperoni Pizza" \
  -d "expand[0]=line_items"
```

### Response

```json
{
  "id": "tax_1NaTW52eZvKYlo2CzE8mXq3R",
  "object": "tax.transaction",
  "created": 1690938353,
  "currency": "usd",
  "customer": null,
  "customer_details": {
    "address": {
      "city": null,
      "country": "US",
      "line1": "354 Oyster Point Blvd",
      "line2": "",
      "postal_code": "94080",
      "state": "CA"
    },
    "address_source": "shipping",
    "ip_address": null,
    "tax_ids": [],
    "taxability_override": "none"
  },
  "line_items": {
    "object": "list",
    "data": [
      {
        "id": "tax_li_ONDyR4kVb1rT9a",
        "object": "tax.transaction_line_item",
        "amount": -1499,
        "amount_tax": -148,
        "livemode": false,
        "metadata": null,
        "product": null,
        "quantity": 1,
        "reference": "refund of Pepperoni Pizza",
        "reversal": {
          "original_line_item": "tax_li_ONDxh8JZw14sP8"
        },
        "tax_behavior": "exclusive",
        "tax_code": "txcd_40060003",
        "type": "reversal"
      }
    ],
    "has_more": false,
    "url": "/v1/tax/transactions/tax_1NaTW52eZvKYlo2CzE8mXq3R/line_items"
  },
  "livemode": false,
  "metadata": null,
  "posted_at": 1690932566,
  "reference": "myOrder_123-refund_1",
  "reversal": {
    "original_transaction": "tax_1NaTVd2eZvKYlo2CoOX2Nf7P"
  },
  "shipping_cost": null,
  "tax_date": 1690938353,
  "type": "reversal"
}
```

## Parameters

- `mode` (enum, required)
  If `partial`, the provided line item or shipping cost amounts are reversed. If `full`, the original transaction is fully reversed.
Possible enum values:
  - `full`
    The original transaction is fully reversed.

  - `partial`
    The provided line item amounts are reversed.

- `original_transaction` (string, required)
  The ID of the Transaction to partially or fully reverse.

- `reference` (string, required)
  A custom identifier for this reversal, such as `myOrder_123-refund_1`, which must be unique across all transactions. The reference helps identify this reversal transaction in exported [tax reports](https://docs.stripe.com/tax/reports.md).

  The maximum length is 500 characters.

- `flat_amount` (integer, required if mode=partial and line_items nor shipping_cost provided)
  A flat amount to reverse across the entire transaction, in the [smallest currency unit](https://docs.stripe.com/currencies.md#minor-units) in negative. This value represents the total amount to refund from the transaction, including taxes.

- [`line_items`](https://docs.stripe.com/api/tax/transactions/create_reversal.md?query=line_items) (array of objects, required if mode=partial and neither shipping_cost nor flat_amount is provided)
  The line item amounts to reverse.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- [`shipping_cost`](https://docs.stripe.com/api/tax/transactions/create_reversal.md?query=shipping_cost) (object, required if mode=partial and neither line_items nor flat_amount is provided)
  The shipping cost to reverse.

## Returns

A new Tax `Transaction` object representing the reversal.
