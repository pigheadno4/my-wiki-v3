<!-- Source URL: https://docs.stripe.com/api/payment_intents/line_item -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The PaymentIntent LineItem object

### The PaymentIntent LineItem object

```json
{
  "id": "uli_T1KmwLEvkprqQb",
  "object": "payment_intent_amount_details_line_item",
  "discount_amount": 50,
  "payment_method_options": null,
  "product_code": "SKU001",
  "product_name": "Product 001",
  "quantity": 1,
  "tax": {
    "total_tax_amount": 20
  },
  "unit_cost": 2000,
  "unit_of_measure": "each"
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "payment_intent_amount_details_line_item")
  String representing the object’s type. Objects of the same type share the same value.

- `discount_amount` (integer, nullable)
  The discount applied on this line item represented in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal). An integer greater than 0.

  This field is mutually exclusive with the `amount_details[discount_amount]` field.

- [`payment_method_options`](https://docs.stripe.com/api/payment_intents/line_item.md?query=payment_method_options) (object, nullable)
  Payment method-specific information for line items.

- `product_code` (string, nullable)
  The product code of the line item, such as an SKU. Required for L3 rates. At most 12 characters long.

- `product_name` (string)
  The product name of the line item. Required for L3 rates. At most 1024 characters long.

  For Cards, this field is truncated to 26 alphanumeric characters before being sent to the card networks. For PayPal, this field is truncated to 127 characters.

- `quantity` (integer)
  The quantity of items. Required for L3 rates. An integer greater than 0.

- [`tax`](https://docs.stripe.com/api/payment_intents/line_item.md?query=tax) (object, nullable)
  Contains information about the tax on the item.

- `unit_cost` (integer)
  The unit cost of the line item represented in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal). Required for L3 rates. An integer greater than or equal to 0.

- `unit_of_measure` (string, nullable)
  A unit of measure for the line item, such as gallons, feet, meters, etc. Required for L3 rates. At most 12 alphanumeric characters long.
