<!-- Source URL: https://docs.stripe.com/api/products/update -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Update a product

Updates the specific product by setting the values of the parameters passed. Any parameters not provided will be left unchanged.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createProduct
POST /v1/products {"name":"Gold Plan"}

## Request

```curl
curl https://api.stripe.com/v1/products/{{PRODUCT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "metadata[order_id]=6735"
```

### Response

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
  "metadata": {
    "order_id": "6735"
  },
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

## Parameters

- `id` (string, required)
  Unique identifier for the object.

- `active` (boolean, optional)
  Whether the product is available for purchase.

- `default_price` (string, optional)
  The ID of the [Price](https://docs.stripe.com/api/prices.md) object that is the default price for this product.

- `description` (string, optional)
  The product’s description, meant to be displayable to the customer. Use this field to optionally store a long form explanation of the product being sold for your own rendering purposes.

- `images` (array of strings, optional)
  A list of up to 8 URLs of images for this product, meant to be displayable to the customer.

- [`marketing_features`](https://docs.stripe.com/api/products/update.md?query=marketing_features) (array of objects, optional)
  A list of up to 15 marketing features for this product. These are displayed in [pricing tables](https://docs.stripe.com/payments/checkout/pricing-table.md).

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- `name` (string, optional)
  The product’s name, meant to be displayable to the customer.

- [`package_dimensions`](https://docs.stripe.com/api/products/update.md?query=package_dimensions) (object, optional)
  The dimensions of this product for shipping purposes.

- `shippable` (boolean, optional)
  Whether this product is shipped (i.e., physical goods).

- `statement_descriptor` (string, optional)
  An arbitrary string to be displayed on your customer’s credit card or bank statement. While most banks display this information consistently, some may display it incorrectly or not at all.

  This may be up to 22 characters. The statement description may not include `<`, `>`, `\`, `"`, `'` characters, and will appear on your customer’s statement in capital letters. Non-ASCII characters are automatically stripped. It must contain at least one letter. May only be set if `type=service`. Only used for subscription payments.

  The maximum length is 22 characters.

- `tax_code` (string, recommended if calculating taxes)
  A [tax code](https://docs.stripe.com/tax/tax-categories.md) ID.

- [`tax_details`](https://docs.stripe.com/api/products/update.md?query=tax_details) (object, recommended if calculating taxes)
  Tax details for this product, including the [tax code](https://docs.stripe.com/tax/tax-codes.md) and an optional performance location.

- `unit_label` (string, optional)
  A label that represents units of this product. When set, this will be included in customers’ receipts, invoices, Checkout, and the customer portal. May only be set if `type=service`.

  The maximum length is 12 characters.

- `url` (string, optional)
  A URL of a publicly-accessible webpage for this product.

## Returns

Returns the product object if the update succeeded.
