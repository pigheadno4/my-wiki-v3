<!-- Source URL: https://docs.stripe.com/api/products/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Product object

### The Product object

```json
{
  "id": "prod_NWjs8kKbJWmuuc",
  "object": "product",
  "active": true,
  "created": 1678833149,
  "default_price": null,
  "description": null,
  "images": [],
  "marketing_features": [],
  "livemode": false,
  "metadata": {},
  "name": "Gold Plan",
  "package_dimensions": null,
  "shippable": null,
  "statement_descriptor": null,
  "tax_code": null,
  "unit_label": null,
  "updated": 1678833149,
  "url": null
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "product")
  String representing the object’s type. Objects of the same type share the same value.

- `active` (boolean)
  Whether the product is currently available for purchase.

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- `default_price` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  The ID of the [Price](https://docs.stripe.com/api/prices.md) object that is the default price for this product.

- `description` (string, nullable)
  The product’s description, meant to be displayable to the customer. Use this field to optionally store a long form explanation of the product being sold for your own rendering purposes.

- `images` (array of strings)
  A list of up to 8 URLs of images for this product, meant to be displayable to the customer.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- [`marketing_features`](https://docs.stripe.com/api/products/object.md?query=marketing_features) (array of objects)
  A list of up to 15 marketing features for this product. These are displayed in [pricing tables](https://docs.stripe.com/payments/checkout/pricing-table.md).

- `metadata` (map)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format.

- `name` (string)
  The product’s name, meant to be displayable to the customer.

- [`package_dimensions`](https://docs.stripe.com/api/products/object.md?query=package_dimensions) (object, nullable)
  The dimensions of this product for shipping purposes.

- `shippable` (boolean, nullable)
  Whether this product is shipped (i.e., physical goods).

- `statement_descriptor` (string, nullable)
  Extra information about a product which will appear on your customer’s credit card statement. In the case that multiple products are billed at once, the first statement descriptor will be used. Only used for subscription payments.

- `tax_code` (string, nullable, expandable (can be expanded into an object with the `expand` request parameter))
  A [tax code](https://docs.stripe.com/tax/tax-categories.md) ID.

- [`tax_details`](https://docs.stripe.com/api/products/object.md?query=tax_details) (object, nullable)
  Tax details for this product, including the [tax code](https://docs.stripe.com/tax/tax-codes.md) and an optional performance location.

- `unit_label` (string, nullable)
  A label that represents units of this product. When set, this will be included in customers’ receipts, invoices, Checkout, and the customer portal.

- `updated` (timestamp)
  Time at which the object was last updated. Measured in seconds since the Unix epoch.

- `url` (string, nullable)
  A URL of a publicly-accessible webpage for this product.
