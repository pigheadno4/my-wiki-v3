<!-- Source URL: https://developer.paypal.com/api/rest/integration/commerce-cart-api/reference.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Commerce Cart API reference
description: Look up Commerce Cart API endpoints, request and response fields,
  and error codes.
---

# Commerce Cart API reference (/api/rest/integration/commerce-cart-api/reference)



Use this reference to look up Commerce Cart API endpoints, request and response fields, and error codes.

## Base URLs [#base-urls]

* Sandbox: `https://api-m.sandbox.paypal.com`
* Live: `https://api-m.paypal.com`

## Authentication [#authentication]

The Commerce Cart API uses OAuth 2.0 authentication. Include an access token in the `Authorization` header for all requests. To obtain tokens, exchange your client credentials at `/v1/oauth2/token`. See the [PayPal security guidelines for developers](/api/rest/reference/info-security-guidelines) for complete authentication setup.

**Required scopes:**

| Scope                                                                 | Description                                              |
| --------------------------------------------------------------------- | -------------------------------------------------------- |
| `https://uri.paypal.com/services/commerce/carts/readwrite`            | Standard cart operations (create, update, complete, get) |
| `https://uri.paypal.com/services/commerce/carts/firstparty-readwrite` | First-party integration operations                       |

## Endpoints [#endpoints]

The following section lists all Commerce Cart API endpoints, including request and response fields, sample requests and responses, and error codes. All endpoints are relative to the base URL.

### Create a cart [#create-a-cart]

Create a new commerce cart with selected items from the seller's storefront by calling the following endpoint.

```bash
POST /v1/commerce/carts
```

Send all items the customer wants to purchase in a single request. Creating a single cart for all items results in a single payment, combined shipping, and fewer steps for the customer.

#### Request headers [#request-headers]

| Header              | Required | Description                                                                                                                                                                                                                            |
| ------------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Authorization`     | Yes      | Bearer token from OAuth authentication. Format: `Bearer YOUR-ACCESS-TOKEN`                                                                                                                                                             |
| `Content-Type`      | Yes      | Must be `application/json`                                                                                                                                                                                                             |
| `PayPal-Request-Id` | No       | Unique ID for idempotent requests. Prevents duplicate carts on retry. If you send the same ID again within 72 hours, the API returns HTTP `200` with the existing cart instead of creating a duplicate. A new cart returns HTTP `201`. |

#### Request body [#request-body]

| Field                             | Type   | Required | Description                                                                                           |
| --------------------------------- | ------ | -------- | ----------------------------------------------------------------------------------------------------- |
| `items`                           | array  | Yes      | Array of items to add to the cart                                                                     |
| `items[].item_id`                 | string | Yes      | PayPal item ID from the seller's catalog                                                              |
| `items[].quantity`                | string | Yes      | Quantity to purchase. Must be a whole number as a string.                                             |
| `customer`                        | object | No       | Customer information                                                                                  |
| `customer.name`                   | object | No       | Customer name                                                                                         |
| `customer.name.given_name`        | string | No       | Customer first name                                                                                   |
| `customer.name.surname`           | string | No       | Customer last name                                                                                    |
| `customer.phone`                  | object | No       | Customer phone number                                                                                 |
| `customer.phone.country_code`     | string | No       | Phone country code (for example, `1` for US)                                                          |
| `customer.phone.national_number`  | string | No       | Phone number without country code                                                                     |
| `customer.email_address`          | string | No       | Customer email address                                                                                |
| `shipping_address`                | object | No       | Shipping address for the order                                                                        |
| `shipping_address.address_line_1` | string | No       | Street address                                                                                        |
| `shipping_address.address_line_2` | string | No       | Apartment, suite, or unit number                                                                      |
| `shipping_address.admin_area_2`   | string | No       | City                                                                                                  |
| `shipping_address.admin_area_1`   | string | No       | State or province code                                                                                |
| `shipping_address.postal_code`    | string | No       | ZIP or postal code                                                                                    |
| `shipping_address.country_code`   | string | No       | Two-letter ISO 3166-1 country code                                                                    |
| `billing_address`                 | object | No       | Billing address for the order. Fully supported at cart creation. See [Address](#address).             |
| `billing_address.address_line_1`  | string | No       | Street address                                                                                        |
| `billing_address.address_line_2`  | string | No       | Apartment, suite, or unit number                                                                      |
| `billing_address.admin_area_2`    | string | No       | City                                                                                                  |
| `billing_address.admin_area_1`    | string | No       | State or province code                                                                                |
| `billing_address.postal_code`     | string | No       | ZIP or postal code                                                                                    |
| `billing_address.country_code`    | string | No       | Two-letter ISO 3166-1 country code                                                                    |
| `payment_method`                  | object | No       | Payment method options at creation time if cart is approved.                                          |
| `payment_method.paypal`           | object | No       | PayPal wallet payment options.                                                                        |
| `payment_method.paypal.vault`     | object | No       | Requests a partner-owned vault artifact alongside this purchase. See [Vault request](#vault-request). |

#### Response [#response]

Returns HTTP `201 Created` for new carts, or HTTP `200 OK` for idempotent retries when the `PayPal-Request-Id` matches a previously processed request. The `200` response returns the same cart that was created by the original request.

| Field                      | Type   | Description                                                                                          |
| -------------------------- | ------ | ---------------------------------------------------------------------------------------------------- |
| `id`                       | string | Unique cart identifier. Use for all subsequent operations.                                           |
| `status`                   | string | Cart status. See [Cart status values](#cart-status).                                                 |
| `merchant_domain`          | string | Domain of the seller storefront                                                                      |
| `customer`                 | object | Customer information if provided in request                                                          |
| `payment_method_options`   | array  | Available payment methods. See [Payment method option](#payment-method-option).                      |
| `shipping_address`         | object | Shipping address if provided. See [Address](#address).                                               |
| `billing_address`          | object | Billing address if provided. See [Address](#address).                                                |
| `shipping_options`         | array  | Available shipping options. See [Shipping option](#shipping-option).                                 |
| `total_amount`             | object | Total cart amount. See [Money](#money).                                                              |
| `shipping_amount`          | object | Shipping cost amount. Conditionally populated when shipping option is selected. See [Money](#money). |
| `discount_amount`          | object | Discount applied to the cart. Conditionally populated when discounts apply. See [Money](#money).     |
| `subtotal_amount`          | object | Subtotal before tax, shipping, and discounts. Conditionally populated. See [Money](#money).          |
| `shipping_discount_amount` | object | Discount applied specifically to shipping costs. Conditionally populated. See [Money](#money).       |
| `handling_amount`          | object | Handling or processing fee. Conditionally populated depending on the seller. See [Money](#money).    |
| `insurance_amount`         | object | Optional shipping insurance cost. Conditionally populated. See [Money](#money).                      |
| `custom_charges_amount`    | object | Additional seller fees, such as gift wrapping. Conditionally populated. See [Money](#money).         |
| `tax_amount`               | object | Total tax amount. See [Money](#money).                                                               |
| `items`                    | array  | Items in the cart with calculated pricing. See [Cart item](#cart-item).                              |
| `validation_issues`        | array  | Issues found during cart validation. See [Validation issue](#validation-issue).                      |
| `create_time`              | string | ISO 8601 timestamp when cart was created                                                             |
| `update_time`              | string | ISO 8601 timestamp of last update                                                                    |
| `links`                    | array  | HATEOAS links for available operations. See [Link](#link).                                           |

#### Code sample [#code-sample]

```bash [expandable]
curl -X POST https://api-m.sandbox.paypal.com/v1/commerce/carts \
  -H "Authorization: Bearer YOUR-ACCESS-TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {
        "item_id": "PAYPAL-ITEM-ID-1",
        "quantity": "2"
      },
      {
        "item_id": "PAYPAL-ITEM-ID-2",
        "quantity": "1"
      }
    ],
    "customer": {
      "name": {
        "given_name": "John",
        "surname": "Doe"
      },
      "email_address": "customer@example.com"
    },
    "shipping_address": {
      "address_line_1": "500 Hillside Street",
      "address_line_2": "#100",
      "admin_area_2": "San Jose",
      "admin_area_1": "CA",
      "postal_code": "95131",
      "country_code": "US"
    }
  }'
```

#### Sample response [#sample-response]

Item `tax_amount` is per unit: the cart `tax_amount` is the sum of each item's tax multiplied by its quantity.

```json [expandable]
{
  "id": "5O190127TN364715T",
  "status": "CREATED",
  "merchant_domain": "storefront.com",
  "customer": {
    "name": {
      "given_name": "John",
      "surname": "Doe"
    },
    "email_address": "customer@example.com"
  },
  "payment_method_options": [
    {
      "type": "PAYPAL",
      "description": "PayPal Account"
    }
  ],
  "shipping_address": {
    "address_line_1": "500 Hillside Street",
    "address_line_2": "#100",
    "admin_area_2": "San Jose",
    "admin_area_1": "CA",
    "postal_code": "95131",
    "country_code": "US"
  },
  "shipping_options": [
    {
      "id": "STORE00020202",
      "label": "Free Shipping",
      "type": "SHIPPING",
      "amount": {
        "currency_code": "USD",
        "value": "0.00"
      },
      "selected": true
    }
  ],
  "total_amount": {
    "value": "51.50",
    "currency_code": "USD"
  },
  "tax_amount": {
    "value": "6.50",
    "currency_code": "USD"
  },
  "items": [
    {
      "item_id": "PAYPAL-ITEM-ID-1",
      "quantity": "2",
      "tax_amount": {
        "value": "2.00",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "10.00",
        "currency_code": "USD"
      }
    },
    {
      "item_id": "PAYPAL-ITEM-ID-2",
      "quantity": "1",
      "tax_amount": {
        "value": "2.50",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "25.00",
        "currency_code": "USD"
      }
    }
  ],
  "create_time": "2025-06-01T21:20:49Z",
  "update_time": "2025-06-01T21:20:49Z",
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/update",
      "rel": "update",
      "method": "POST"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/complete",
      "rel": "complete",
      "method": "POST"
    }
  ]
}
```

#### Errors [#errors]

| HTTP Code | Error                    | Description                                                                      |
| --------- | ------------------------ | -------------------------------------------------------------------------------- |
| `400`     | `INVALID_REQUEST`        | Request is malformed or missing required fields                                  |
| `401`     | `AUTHENTICATION_FAILURE` | Authentication failed due to missing authorization header or invalid credentials |
| `403`     | `NOT_AUTHORIZED`         | Insufficient permissions to create a cart                                        |
| `422`     | `UNPROCESSABLE_ENTITY`   | Item not found or business validation failed                                     |
| `500`     | `INTERNAL_SERVER_ERROR`  | Server error. Retry with exponential backoff.                                    |

### Get cart details [#get-cart-details]

Retrieve the current state of a cart, including items, totals, and available options, by calling the following endpoint.

```bash
GET /v1/commerce/carts/{cart_id}
```

#### Path parameters [#path-parameters]

| Parameter | Type   | Description                                        |
| --------- | ------ | -------------------------------------------------- |
| `cart_id` | string | Unique cart identifier returned from Create a cart |

#### Request headers [#request-headers-1]

| Header          | Required | Description                                                                |
| --------------- | -------- | -------------------------------------------------------------------------- |
| `Authorization` | Yes      | Bearer token from OAuth authentication. Format: `Bearer YOUR-ACCESS-TOKEN` |

#### Response [#response-1]

| Field                      | Type   | Description                                                                                       |
| -------------------------- | ------ | ------------------------------------------------------------------------------------------------- |
| `id`                       | string | Unique cart identifier                                                                            |
| `status`                   | string | Cart status. See [Cart status values](#cart-status).                                              |
| `merchant_domain`          | string | Domain of the seller storefront                                                                   |
| `payment_method`           | object | Payment method details if cart is approved. See [Payment method](#payment-method).                |
| `payment_method_options`   | array  | Available payment methods. See [Payment method option](#payment-method-option).                   |
| `customer`                 | object | Customer information if provided                                                                  |
| `shipping_address`         | object | Shipping address. See [Address](#address).                                                        |
| `billing_address`          | object | Billing address. See [Address](#address).                                                         |
| `shipping_options`         | array  | Available shipping options. See [Shipping option](#shipping-option).                              |
| `total_amount`             | object | Total cart amount. See [Money](#money).                                                           |
| `shipping_amount`          | object | Shipping cost amount. Conditionally populated. See [Money](#money).                               |
| `discount_amount`          | object | Discount applied to the cart. Conditionally populated. See [Money](#money).                       |
| `subtotal_amount`          | object | Subtotal before tax, shipping, and discounts. Conditionally populated. See [Money](#money).       |
| `shipping_discount_amount` | object | Discount applied specifically to shipping costs. Conditionally populated. See [Money](#money).    |
| `handling_amount`          | object | Handling or processing fee. Conditionally populated depending on the seller. See [Money](#money). |
| `insurance_amount`         | object | Optional shipping insurance cost. Conditionally populated. See [Money](#money).                   |
| `custom_charges_amount`    | object | Additional seller fees, such as gift wrapping. Conditionally populated. See [Money](#money).      |
| `tax_amount`               | object | Total tax amount. See [Money](#money).                                                            |
| `items`                    | array  | Items in the cart. See [Cart item](#cart-item).                                                   |
| `validation_issues`        | array  | Issues found during cart validation. See [Validation issue](#validation-issue).                   |
| `create_time`              | string | ISO 8601 timestamp when cart was created                                                          |
| `update_time`              | string | ISO 8601 timestamp of last update                                                                 |
| `links`                    | array  | HATEOAS links for available operations. See [Link](#link).                                        |

#### Code sample [#code-sample-1]

Retrieve the current state of a cart by its ID.

```bash
curl -X GET https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T \
  -H "Authorization: Bearer YOUR-ACCESS-TOKEN"
```

#### Sample response [#sample-response-1]

Item `tax_amount` is per unit: the cart `tax_amount` is the sum of each item's tax multiplied by its quantity.

```json [expandable]
{
  "id": "5O190127TN364715T",
  "status": "APPROVED",
  "merchant_domain": "storefront.com",
  "payment_method": {
    "paypal": {
      "email_address": "customer@paypal.com",
      "account_id": "QYR5Z8XDVJNXQ",
      "name": {
        "given_name": "John",
        "surname": "Doe"
      }
    }
  },
  "payment_method_options": [
    {
      "type": "PAYPAL",
      "description": "PayPal Account"
    }
  ],
  "shipping_address": {
    "address_line_1": "500 Hillside Street",
    "address_line_2": "#100",
    "admin_area_2": "San Jose",
    "admin_area_1": "CA",
    "postal_code": "95131",
    "country_code": "US"
  },
  "shipping_options": [
    {
      "id": "STORE00020202",
      "label": "Free Shipping",
      "type": "SHIPPING",
      "amount": {
        "currency_code": "USD",
        "value": "0.00"
      },
      "selected": true
    },
    {
      "id": "STORE00020203",
      "label": "Express Shipping",
      "type": "SHIPPING",
      "amount": {
        "currency_code": "USD",
        "value": "5.99"
      },
      "selected": false
    }
  ],
  "total_amount": {
    "value": "51.50",
    "currency_code": "USD"
  },
  "tax_amount": {
    "value": "6.50",
    "currency_code": "USD"
  },
  "items": [
    {
      "item_id": "PAYPAL-ITEM-ID-1",
      "quantity": "2",
      "tax_amount": {
        "value": "2.00",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "10.00",
        "currency_code": "USD"
      }
    },
    {
      "item_id": "PAYPAL-ITEM-ID-2",
      "quantity": "1",
      "tax_amount": {
        "value": "2.50",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "25.00",
        "currency_code": "USD"
      }
    }
  ],
  "create_time": "2025-07-14T21:20:49Z",
  "update_time": "2025-07-14T21:20:49Z",
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/update",
      "rel": "update",
      "method": "POST"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/complete",
      "rel": "complete",
      "method": "POST"
    }
  ]
}
```

#### Errors [#errors-1]

| HTTP Code | Error                    | Description                                                                      |
| --------- | ------------------------ | -------------------------------------------------------------------------------- |
| `401`     | `AUTHENTICATION_FAILURE` | Authentication failed due to missing authorization header or invalid credentials |
| `403`     | `NOT_AUTHORIZED`         | Insufficient permissions to access cart                                          |
| `404`     | `RESOURCE_NOT_FOUND`     | Cart does not exist                                                              |
| `500`     | `INTERNAL_SERVER_ERROR`  | Server error. Retry with exponential backoff.                                    |

### Update a cart [#update-a-cart]

Update cart details, including items, shipping address, billing address, or shipping option selection, by calling the following endpoint.

```bash
POST /v1/commerce/carts/{cart_id}/update
```

When updating items, send the complete item list in each request. The API replaces the entire item list with what you provide.

#### Path parameters [#path-parameters-1]

| Parameter | Type   | Description            |
| --------- | ------ | ---------------------- |
| `cart_id` | string | Unique cart identifier |

#### Request headers [#request-headers-2]

| Header          | Required | Description                                                                |
| --------------- | -------- | -------------------------------------------------------------------------- |
| `Authorization` | Yes      | Bearer token from OAuth authentication. Format: `Bearer YOUR-ACCESS-TOKEN` |
| `Content-Type`  | Yes      | Must be `application/json`                                                 |

#### Request body [#request-body-1]

All fields are optional. Include only the fields you want to update.

| Field                             | Type   | Required                                     | Description                                                                                                                                                                                               |
| --------------------------------- | ------ | -------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `items`                           | array  | No                                           | Full replacement list of items. Send the complete item list. Items not included are removed from the cart. To add an item, include it alongside existing items. To remove an item, omit it from the list. |
| `items[].item_id`                 | string | Yes (if `items` provided)                    | PayPal item ID from the seller's catalog                                                                                                                                                                  |
| `items[].quantity`                | string | Yes (if `items` provided)                    | Quantity to purchase (as a string)                                                                                                                                                                        |
| `shipping_address`                | object | No                                           | Updated shipping address. See [Address](#address).                                                                                                                                                        |
| `shipping_address.address_line_1` | string | No                                           | Street address                                                                                                                                                                                            |
| `shipping_address.address_line_2` | string | No                                           | Apartment, suite, or unit number                                                                                                                                                                          |
| `shipping_address.admin_area_2`   | string | No                                           | City                                                                                                                                                                                                      |
| `shipping_address.admin_area_1`   | string | No                                           | State or province code                                                                                                                                                                                    |
| `shipping_address.postal_code`    | string | No                                           | ZIP or postal code                                                                                                                                                                                        |
| `shipping_address.country_code`   | string | No                                           | Two-letter ISO 3166-1 country code                                                                                                                                                                        |
| `billing_address`                 | object | No                                           | Updated billing address. See [Address](#address).                                                                                                                                                         |
| `billing_address.address_line_1`  | string | No                                           | Street address                                                                                                                                                                                            |
| `billing_address.address_line_2`  | string | No                                           | Apartment, suite, or unit number                                                                                                                                                                          |
| `billing_address.admin_area_2`    | string | No                                           | City                                                                                                                                                                                                      |
| `billing_address.admin_area_1`    | string | No                                           | State or province code                                                                                                                                                                                    |
| `billing_address.postal_code`     | string | No                                           | ZIP or postal code                                                                                                                                                                                        |
| `billing_address.country_code`    | string | No                                           | Two-letter ISO 3166-1 country code                                                                                                                                                                        |
| `selected_shipping_option`        | object | No                                           | Shipping option to select for the cart                                                                                                                                                                    |
| `selected_shipping_option.id`     | string | Yes (if `selected_shipping_option` provided) | ID of the shipping option to select. Must match an `id` from the `shipping_options` array.                                                                                                                |
| `selected_shipping_option.label`  | string | No                                           | Display label for the shipping option                                                                                                                                                                     |
| `selected_shipping_option.amount` | object | No                                           | Shipping cost. See [Money](#money).                                                                                                                                                                       |
| `customer`                        | object | No                                           | Updated customer information.                                                                                                                                                                             |
| `customer.name`                   | object | No                                           | Customer name.                                                                                                                                                                                            |
| `customer.name.given_name`        | string | No                                           | Customer first name.                                                                                                                                                                                      |
| `customer.name.surname`           | string | No                                           | Customer last name.                                                                                                                                                                                       |
| `customer.email_address`          | string | No                                           | Customer email address.                                                                                                                                                                                   |

#### Response [#response-2]

| Field                      | Type   | Description                                                                                                                                       |
| -------------------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                       | string | Unique cart identifier                                                                                                                            |
| `status`                   | string | Cart status. See [Cart status values](#cart-status).                                                                                              |
| `merchant_domain`          | string | Domain of the seller storefront                                                                                                                   |
| `payment_method`           | object | Payment method details if cart is approved. See [Payment method](#payment-method).                                                                |
| `payment_method_options`   | array  | Available payment methods. See [Payment method option](#payment-method-option).                                                                   |
| `shipping_address`         | object | Updated shipping address. See [Address](#address).                                                                                                |
| `billing_address`          | object | Updated billing address. See [Address](#address).                                                                                                 |
| `shipping_options`         | array  | Available shipping options. See [Shipping option](#shipping-option).                                                                              |
| `total_amount`             | object | Recalculated total amount. See [Money](#money).                                                                                                   |
| `shipping_amount`          | object | Shipping cost amount. Conditionally populated. See [Money](#money).                                                                               |
| `discount_amount`          | object | Discount applied to the cart. Conditionally populated. See [Money](#money).                                                                       |
| `subtotal_amount`          | object | Subtotal before tax, shipping, and discounts. Conditionally populated. See [Money](#money).                                                       |
| `shipping_discount_amount` | object | Discount applied specifically to shipping costs. Conditionally populated. See [Money](#money).                                                    |
| `handling_amount`          | object | Handling or processing fee. Conditionally populated depending on the seller. See [Money](#money).                                                 |
| `insurance_amount`         | object | Optional shipping insurance cost. Conditionally populated. See [Money](#money).                                                                   |
| `custom_charges_amount`    | object | Additional seller fees, such as gift wrapping. Conditionally populated. See [Money](#money).                                                      |
| `tax_amount`               | object | Recalculated tax amount. See [Money](#money).                                                                                                     |
| `items`                    | array  | Updated list of items in the cart with recalculated pricing. Reflects the full replacement list sent in the request. See [Cart item](#cart-item). |
| `validation_issues`        | array  | Any validation issues with the updated cart. See [Validation issue](#validation-issue).                                                           |
| `create_time`              | string | ISO 8601 timestamp when cart was created                                                                                                          |
| `update_time`              | string | ISO 8601 timestamp of this update                                                                                                                 |
| `links`                    | array  | HATEOAS links for available operations. See [Link](#link).                                                                                        |

#### Update a shipping address [#update-a-shipping-address]

**Sample request**

```bash [expandable]
curl -X POST https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/update \
  -H "Authorization: Bearer YOUR-ACCESS-TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "shipping_address": {
      "address_line_1": "500 Hillside Street",
      "address_line_2": "#100",
      "admin_area_2": "San Jose",
      "admin_area_1": "CA",
      "postal_code": "95131",
      "country_code": "US"
    }
  }'
```

**Sample response**

Item `tax_amount` is per unit: the cart `tax_amount` is the sum of each item's tax multiplied by its quantity.

```json [expandable]
{
  "id": "5O190127TN364715T",
  "status": "CREATED",
  "merchant_domain": "storefront.com",
  "payment_method_options": [
    {
      "type": "PAYPAL",
      "description": "PayPal Account"
    }
  ],
  "shipping_address": {
    "address_line_1": "500 Hillside Street",
    "address_line_2": "#100",
    "admin_area_2": "San Jose",
    "admin_area_1": "CA",
    "postal_code": "95131",
    "country_code": "US"
  },
  "shipping_options": [
    {
      "id": "STORE00020202",
      "label": "Free Shipping",
      "type": "SHIPPING",
      "amount": {
        "currency_code": "USD",
        "value": "0.00"
      },
      "selected": true
    }
  ],
  "total_amount": {
    "value": "51.50",
    "currency_code": "USD"
  },
  "tax_amount": {
    "value": "6.50",
    "currency_code": "USD"
  },
  "items": [
    {
      "item_id": "PAYPAL-ITEM-ID-1",
      "quantity": "2",
      "tax_amount": {
        "value": "2.00",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "10.00",
        "currency_code": "USD"
      }
    },
    {
      "item_id": "PAYPAL-ITEM-ID-2",
      "quantity": "1",
      "tax_amount": {
        "value": "2.50",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "25.00",
        "currency_code": "USD"
      }
    }
  ],
  "create_time": "2025-06-01T21:20:49Z",
  "update_time": "2025-06-01T21:45:49Z",
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/update",
      "rel": "update",
      "method": "POST"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/complete",
      "rel": "complete",
      "method": "POST"
    }
  ]
}
```

#### Replace an item list [#replace-an-item-list]

Add a third item and keep the existing two.

**Sample request**

```bash [expandable]
curl -X POST https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/update \
  -H "Authorization: Bearer YOUR-ACCESS-TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "items": [
      {
        "item_id": "PAYPAL-ITEM-ID-1",
        "quantity": "2"
      },
      {
        "item_id": "PAYPAL-ITEM-ID-2",
        "quantity": "1"
      },
      {
        "item_id": "PAYPAL-ITEM-ID-3",
        "quantity": "1"
      }
    ]
  }'
```

**Sample response**

Item `tax_amount` is per unit: the cart `tax_amount` is the sum of each item's tax multiplied by its quantity.

```json [expandable]
{
  "id": "5O190127TN364715T",
  "status": "CREATED",
  "merchant_domain": "storefront.com",
  "payment_method": {
    "paypal": {
      "name": {
        "given_name": "John",
        "surname": "Doe"
      }
    }
  },
  "payment_method_options": [
    {
      "type": "PAYPAL",
      "description": "PayPal Account"
    }
  ],
  "shipping_address": {
    "address_line_1": "500 Hillside Street",
    "address_line_2": "#100",
    "admin_area_2": "San Jose",
    "admin_area_1": "CA",
    "postal_code": "95131",
    "country_code": "US"
  },
  "shipping_options": [
    {
      "id": "STORE00020202",
      "label": "Free Shipping",
      "type": "SHIPPING",
      "amount": {
        "currency_code": "USD",
        "value": "0.00"
      },
      "selected": true
    }
  ],
  "total_amount": {
    "value": "68.00",
    "currency_code": "USD"
  },
  "tax_amount": {
    "value": "8.00",
    "currency_code": "USD"
  },
  "items": [
    {
      "item_id": "PAYPAL-ITEM-ID-1",
      "quantity": "2",
      "tax_amount": {
        "value": "2.00",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "10.00",
        "currency_code": "USD"
      }
    },
    {
      "item_id": "PAYPAL-ITEM-ID-2",
      "quantity": "1",
      "tax_amount": {
        "value": "2.50",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "25.00",
        "currency_code": "USD"
      }
    },
    {
      "item_id": "PAYPAL-ITEM-ID-3",
      "quantity": "1",
      "tax_amount": {
        "value": "1.50",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "15.00",
        "currency_code": "USD"
      }
    }
  ],
  "create_time": "2025-09-22T18:20:49Z",
  "update_time": "2025-09-22T18:25:49Z",
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/update",
      "rel": "update",
      "method": "POST"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/complete",
      "rel": "complete",
      "method": "POST"
    }
  ]
}
```

#### Update shipping [#update-shipping]

Select a shipping option.

**Sample request**

```bash
curl -X POST https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/update \
  -H "Authorization: Bearer YOUR-ACCESS-TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "selected_shipping_option": {
      "id": "STORE00020203"
    }
  }'
```

#### Sample response [#sample-response-2]

Item `tax_amount` is per unit: the cart `tax_amount` is the sum of each item's tax multiplied by its quantity.

```json [expandable]
{
  "id": "5O190127TN364715T",
  "status": "CREATED",
  "merchant_domain": "storefront.com",
  "payment_method": {
    "paypal": {
      "name": {
        "given_name": "John",
        "surname": "Doe"
      }
    }
  },
  "payment_method_options": [
    {
      "type": "PAYPAL",
      "description": "PayPal Account"
    }
  ],
  "shipping_address": {
    "address_line_1": "500 Hillside Street",
    "address_line_2": "#100",
    "admin_area_2": "San Jose",
    "admin_area_1": "CA",
    "postal_code": "95131",
    "country_code": "US"
  },
  "shipping_options": [
    {
      "id": "STORE00020203",
      "label": "Express Shipping",
      "type": "SHIPPING",
      "amount": {
        "currency_code": "USD",
        "value": "5.99"
      },
      "selected": true
    }
  ],
  "total_amount": {
    "value": "57.49",
    "currency_code": "USD"
  },
  "tax_amount": {
    "value": "6.50",
    "currency_code": "USD"
  },
  "items": [
    {
      "item_id": "PAYPAL-ITEM-ID-1",
      "quantity": "2",
      "tax_amount": {
        "value": "2.00",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "10.00",
        "currency_code": "USD"
      }
    },
    {
      "item_id": "PAYPAL-ITEM-ID-2",
      "quantity": "1",
      "tax_amount": {
        "value": "2.50",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "25.00",
        "currency_code": "USD"
      }
    }
  ],
  "create_time": "2025-06-01T21:20:49Z",
  "update_time": "2025-06-01T22:20:49Z",
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/update",
      "rel": "update",
      "method": "POST"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/complete",
      "rel": "complete",
      "method": "POST"
    }
  ]
}
```

#### Errors [#errors-2]

| HTTP Code | Error                    | Description                                                                                                                                                                                                   |
| --------- | ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `400`     | `INVALID_REQUEST`        | Request is not well formed, is syntactically incorrect, or violates schema. Check `details[].issue` for the cause, such as `FIELD_NOT_PATCHABLE`, `INVALID_PARAMETER_VALUE`, or `MISSING_REQUIRED_PARAMETER`. |
| `401`     | `AUTHENTICATION_FAILURE` | Authentication failed due to missing authorization header or invalid credentials                                                                                                                              |
| `403`     | `NOT_AUTHORIZED`         | Insufficient permissions to update cart                                                                                                                                                                       |
| `404`     | `RESOURCE_NOT_FOUND`     | Cart does not exist                                                                                                                                                                                           |
| `422`     | `UNPROCESSABLE_ENTITY`   | Request is malformed or contains values that are not valid, address not valid, item not found, or business validation failed. Check `details[].business_context` for per-item validation issues.              |
| `500`     | `INTERNAL_SERVER_ERROR`  | Server error. Retry with exponential backoff.                                                                                                                                                                 |

### Complete a cart payment [#complete-a-cart-payment]

Process a payment and finalize the purchase by calling the following endpoint.

```bash
POST /v1/commerce/carts/{cart_id}/complete
```

After completion, the cart status changes to `COMPLETED` and you cannot make further modifications.

If the cart status is already `APPROVED`, the customer has already established a PayPal wallet payment method during approval, so you can omit `payment_method` entirely. If the cart status is `CREATED`, provide exactly one payment source in `payment_method`: `paypal` for a PayPal wallet payment, or `paypal_guest` for a card payment with guest checkout. Supplying both returns a `422 MULTIPLE_PAYMENT_METHOD` error. Supplying neither on a `CREATED` cart returns a `422 PAYMENT_METHOD_REQUIRED` error.

#### Path parameters [#path-parameters-2]

| Parameter | Type   | Description            |
| --------- | ------ | ---------------------- |
| `cart_id` | string | Unique cart identifier |

#### Request headers [#request-headers-3]

| Header              | Required | Description                                                                                                                                                                                                     |
| ------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Authorization`     | Yes      | Bearer token from OAuth authentication. Format: `Bearer YOUR-ACCESS-TOKEN`                                                                                                                                      |
| `Content-Type`      | Yes      | Must be `application/json`                                                                                                                                                                                      |
| `PayPal-Request-Id` | No       | Unique ID for idempotent requests. If you retry with the same ID within 72 hours, the API returns HTTP `200` with the original response instead of processing the payment again. Use a new ID for each payment. |

#### Request body [#request-body-2]

On a cart that's already `APPROVED`, an empty object `{}` completes payment using the PayPal wallet method the customer already established during approval. On a `CREATED` cart, you need to supply a `payment_method`. An empty object returns a `422 PAYMENT_METHOD_REQUIRED` error. Include a request body to specify a guest checkout or request vaulting.

| Field                                         | Type   | Required                         | Description                                                                                                                                                                                                                       |
| --------------------------------------------- | ------ | -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `payment_method`                              | object | No                               | Payment method selection                                                                                                                                                                                                          |
| `payment_method.paypal`                       | object | No                               | PayPal wallet payment options                                                                                                                                                                                                     |
| `payment_method.paypal.vault`                 | object | No                               | Requests a partner-owned vault artifact alongside this purchase, if not already requested at cart creation. See [Vault request](#vault-request).                                                                                  |
| `payment_method.paypal_guest`                 | object | No                               | Completes payment with a vaulted card as a PayPal guest, without requiring the customer to have a PayPal account. Only valid on this endpoint. The API ignores this object when it shows up in a call to create or update a cart. |
| `payment_method.paypal_guest.card_vault_id`   | string | Yes (if `paypal_guest` provided) | Vaulted card token obtained from the PayPal Card Vaulting API.                                                                                                                                                                    |
| `payment_method.paypal_guest.security_code`   | string | No                               | Card security code (3–4 digits). PayPal may require this depending on network and risk context. If required and missing, the API returns a `422` with an itemized list of missing fields.                                         |
| `payment_method.paypal_guest.name`            | object | No                               | Customer name. Provide here to override or supply what wasn't set on the cart. See [Customer](#customer).                                                                                                                         |
| `payment_method.paypal_guest.email_address`   | string | No                               | Customer email address. Provide here to override or supply what wasn't set on the cart.                                                                                                                                           |
| `payment_method.paypal_guest.phone`           | object | No                               | Customer phone number. Provide here to override or supply what wasn't set on the cart. See [Customer](#customer).                                                                                                                 |
| `payment_method.paypal_guest.billing_address` | object | No                               | Billing address. Provide here to override or supply what wasn't set on the cart. See [Address](#address).                                                                                                                         |

To select or change a shipping option, call [Update a cart](#update-a-cart). The Complete a cart payment request doesn't accept `selected_shipping_option`.

#### Response [#response-3]

| Field                      | Type   | Description                                                                                       |
| -------------------------- | ------ | ------------------------------------------------------------------------------------------------- |
| `id`                       | string | Unique cart identifier                                                                            |
| `status`                   | string | Cart status. Value is `COMPLETED` on success.                                                     |
| `merchant_domain`          | string | Domain of the seller storefront                                                                   |
| `payment_method`           | object | Payment method details used for this purchase. See [Payment method](#payment-method).             |
| `shipping_address`         | object | Shipping address for the order. See [Address](#address).                                          |
| `billing_address`          | object | Billing address for the order. See [Address](#address).                                           |
| `shipping_options`         | array  | Selected shipping option. See [Shipping option](#shipping-option).                                |
| `total_amount`             | object | Total amount charged. See [Money](#money).                                                        |
| `shipping_amount`          | object | Shipping cost amount. Conditionally populated. See [Money](#money).                               |
| `discount_amount`          | object | Discount applied to the cart. Conditionally populated. See [Money](#money).                       |
| `subtotal_amount`          | object | Subtotal before tax, shipping, and discounts. Conditionally populated. See [Money](#money).       |
| `shipping_discount_amount` | object | Discount applied specifically to shipping costs. Conditionally populated. See [Money](#money).    |
| `handling_amount`          | object | Handling or processing fee. Conditionally populated depending on the seller. See [Money](#money). |
| `insurance_amount`         | object | Optional shipping insurance cost. Conditionally populated. See [Money](#money).                   |
| `custom_charges_amount`    | object | Additional seller fees, such as gift wrapping. Conditionally populated. See [Money](#money).      |
| `tax_amount`               | object | Tax amount. See [Money](#money).                                                                  |
| `items`                    | array  | Items purchased. See [Cart item](#cart-item).                                                     |
| `validation_issues`        | array  | Issues found during cart validation. See [Validation issue](#validation-issue).                   |
| `payment_confirmation`     | object | Order confirmation details. See [Payment confirmation](#payment-confirmation).                    |
| `create_time`              | string | ISO 8601 timestamp when cart was created                                                          |
| `update_time`              | string | ISO 8601 timestamp of completion                                                                  |
| `links`                    | array  | HATEOAS links. See [Link](#link).                                                                 |

#### Complete a cart payment using a default funding option [#complete-a-cart-payment-using-a-default-funding-option]

Complete payment on an already-`APPROVED` cart using the default funding option, with an empty request body.

**Sample request**

```bash
curl -X POST https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/complete \
  -H "Authorization: Bearer YOUR-ACCESS-TOKEN" \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Sample response**

```json [expandable]
{
  "id": "5O190127TN364715T",
  "status": "COMPLETED",
  "merchant_domain": "storefront.com",
  "payment_method": {
    "paypal": {
      "account_id": "QYR5Z8XDVJNXQ",
      "name": {
        "given_name": "John",
        "surname": "Doe"
      }
    }
  },
  "shipping_address": {
    "address_line_1": "500 Hillside Street",
    "address_line_2": "#100",
    "admin_area_2": "San Jose",
    "admin_area_1": "CA",
    "postal_code": "95131",
    "country_code": "US"
  },
  "total_amount": {
    "value": "22.00",
    "currency_code": "USD"
  },
  "tax_amount": {
    "value": "2.00",
    "currency_code": "USD"
  },
  "payment_confirmation": {
    "merchant_order_number": "ORDER_NUMBER-123456",
    "thank_you_page": "https://storefront.com/thank-you/ORDER_NUMBER-123456",
    "order_tracking_page": "https://storefront.com/track/ORDER_NUMBER-123456"
  },
  "create_time": "2025-06-01T21:20:49Z",
  "update_time": "2025-06-02T21:20:49Z",
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    }
  ]
}
```

#### Complete a cart payment by using a card with guest checkout [#complete-a-cart-payment-by-using-a-card-with-guest-checkout]

Complete a payment using a card with guest checkout by passing a `paypal_guest` object instead of the default PayPal wallet funding.

**Sample request**

```bash
curl -X POST https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/complete \
  -H "Authorization: Bearer YOUR-ACCESS-TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "payment_method": {
      "paypal_guest": {
        "card_vault_id": "VLT-9k2n1m0x",
        "security_code": "123"
      }
    }
  }'
```

**Sample response**

```json [expandable]
{
  "id": "5O190127TN364715T",
  "status": "COMPLETED",
  "merchant_domain": "storefront.com",
  "total_amount": {
    "value": "129.99",
    "currency_code": "USD"
  },
  "payment_method": {
    "paypal_guest": {
      "email_address": "buyer@example.com",
      "name": {
        "given_name": "Pat",
        "surname": "Lee"
      },
      "card": {
        "last_digits": "4567",
        "brand": "VISA"
      }
    }
  },
  "payment_confirmation": {
    "merchant_order_number": "ORDER_NUMBER-123457",
    "thank_you_page": "https://storefront.com/thank-you/ORDER_NUMBER-123457",
    "order_tracking_page": "https://storefront.com/track/ORDER_NUMBER-123457"
  }
}
```

#### Complete a cart payment by using a saved PayPal payment method [#complete-a-cart-payment-by-using-a-saved-paypal-payment-method]

Request a vault artifact alongside payment by including `payment_method.paypal.vault` on an already-`APPROVED` cart.

**Sample request**

```bash [expandable]
curl -X POST https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/complete \
  -H "Authorization: Bearer YOUR-ACCESS-TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "payment_method": {
      "paypal": {
        "vault": {
          "store_in_vault": "ON_COMPLETION",
          "usage_pattern": "UNSCHEDULED_POSTPAID",
          "description": "Save PayPal for future charges",
          "customer_type": "CONSUMER"
        }
      }
    }
  }'
```

**Sample response**

```json [expandable]
{
  "id": "5O190127TN364715T",
  "status": "COMPLETED",
  "merchant_domain": "storefront.com",
  "payment_method": {
    "paypal": {
      "account_id": "QYR5Z8XDVJNXQ",
      "vault": {
        "id": "3U839123ABC12345X",
        "status": "VAULTED",
        "links": [
          {
            "href": "https://api-m.sandbox.paypal.com/v3/vault/payment-tokens/3U839123ABC12345X",
            "rel": "self",
            "method": "GET"
          },
          {
            "href": "https://api-m.sandbox.paypal.com/v3/vault/payment-tokens/3U839123ABC12345X",
            "rel": "delete",
            "method": "DELETE"
          }
        ]
      }
    }
  },
  "payment_confirmation": {
    "merchant_order_number": "ORDER_NUMBER-123456",
    "thank_you_page": "https://storefront.com/thank-you/ORDER_NUMBER-123456",
    "order_tracking_page": "https://storefront.com/track/ORDER_NUMBER-123456"
  }
}
```

If the purchase succeeds but vault creation fails, the cart still completes and `payment_method.paypal.vault.status` returns `FAILED` instead of blocking the purchase.

#### Errors [#errors-3]

| HTTP Code | Error                        | Description                                                                                                                                                                              |
| --------- | ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `400`     | `INVALID_REQUEST`            | Request is malformed or contains values that are not valid                                                                                                                               |
| `401`     | `AUTHENTICATION_FAILURE`     | Authentication failed due to missing authorization header or invalid credentials                                                                                                         |
| `403`     | `NOT_AUTHORIZED`             | Insufficient permissions to complete payment                                                                                                                                             |
| `404`     | `RESOURCE_NOT_FOUND`         | Cart does not exist                                                                                                                                                                      |
| `422`     | `UNPROCESSABLE_ENTITY`       | Cart not ready for payment or validation failed. Check `details[].business_context` for per-item validation issues. Do not attempt checkout on a cart with unresolved validation issues. |
| `422`     | `MULTIPLE_PAYMENT_METHOD`    | More than one payment source was provided in `payment_method`. Provide either `paypal` or `paypal_guest`, not both.                                                                      |
| `422`     | `PAYMENT_METHOD_REQUIRED`    | The cart is `CREATED` (not yet `APPROVED`) and no payment source was provided in `payment_method`.                                                                                       |
| `422`     | `INVALID_VAULT_ID`           | The `card_vault_id` is invalid, expired, or cannot be resolved.                                                                                                                          |
| `422`     | `PAYPAL_XO_APPROVAL_FAILURE` | The card issuer or network declined the guest payment.                                                                                                                                   |
| `500`     | `INTERNAL_SERVER_ERROR`      | Server error. Retry with exponential backoff.                                                                                                                                            |

If PayPal needs additional information to process a `paypal_guest` payment, such as a missing security code, name, phone number, or address, the API returns an extended `422` response with one `details[]` entry per missing field. See [Extended 422 error response](#extended-422-error-response) for the structure, and resolve each field named in `details[].field` before retrying.

## Objects [#objects]

Use these objects to understand the structure of request and response fields in this API.

### Address [#address]

Postal address for shipping or billing.

| Field            | Type   | Description                                   |
| ---------------- | ------ | --------------------------------------------- |
| `id`             | string | Address identifier (from PayPal wallet)       |
| `address_line_1` | string | Street address, P.O. box, or company name     |
| `address_line_2` | string | Apartment, suite, unit, or building number    |
| `admin_area_2`   | string | City, town, or village                        |
| `admin_area_1`   | string | State, province, or region code               |
| `postal_code`    | string | ZIP or postal code                            |
| `country_code`   | string | Two-letter ISO 3166-1 country code            |
| `recipient_name` | string | Name of the recipient (wallet addresses only) |

### Billing address [#billing-address]

Billing address for the order. Uses the same structure as [Address](#address).

| Field            | Type   | Description                                |
| ---------------- | ------ | ------------------------------------------ |
| `address_line_1` | string | Street address, P.O. box, or company name  |
| `address_line_2` | string | Apartment, suite, unit, or building number |
| `admin_area_2`   | string | City, town, or village                     |
| `admin_area_1`   | string | State, province, or region code            |
| `postal_code`    | string | ZIP or postal code                         |
| `country_code`   | string | Two-letter ISO 3166-1 country code         |

### Cart item [#cart-item]

Item in a shopping cart with pricing.

| Field         | Type   | Description                          |
| ------------- | ------ | ------------------------------------ |
| `item_id`     | string | PayPal item identifier               |
| `quantity`    | string | Quantity of this item in cart        |
| `unit_amount` | object | Price per unit. See [Money](#money). |
| `tax_amount`  | object | Tax per unit. See [Money](#money).   |

### Customer [#customer]

Customer information for the order.

| Field                   | Type   | Description                           |
| ----------------------- | ------ | ------------------------------------- |
| `name`                  | object | Customer name                         |
| `name.given_name`       | string | First name                            |
| `name.surname`          | string | Last name                             |
| `phone`                 | object | Phone number                          |
| `phone.country_code`    | string | Phone country code (for example, `1`) |
| `phone.national_number` | string | Phone number without country code     |
| `email_address`         | string | Email address                         |

### Link [#link]

HATEOAS link for available operations.

| Field    | Type   | Description                                                 |
| -------- | ------ | ----------------------------------------------------------- |
| `href`   | string | URL for the operation                                       |
| `rel`    | string | Link relation type (`self`, `update`, `complete`, `delete`) |
| `method` | string | HTTP method (`GET`, `POST`, `DELETE`)                       |

### Money [#money]

Monetary amount with currency.

| Field           | Type   | Description                                              |
| --------------- | ------ | -------------------------------------------------------- |
| `value`         | string | Amount as a decimal string (for example, `22.00`)        |
| `currency_code` | string | Three-letter ISO 4217 currency code (for example, `USD`) |

### Payment card [#payment-card]

Masked card details for a completed guest payment.

| Field         | Type   | Description                                |
| ------------- | ------ | ------------------------------------------ |
| `brand`       | string | Card brand. See [Card brand](#card-brand). |
| `last_digits` | string | Last four digits of the card number        |

### Payment confirmation [#payment-confirmation]

Order confirmation from the seller after payment completion.

| Field                   | Type   | Description                                 |
| ----------------------- | ------ | ------------------------------------------- |
| `merchant_order_number` | string | Seller's order number for tracking          |
| `thank_you_page`        | string | URL to the seller's thank-you page          |
| `order_tracking_page`   | string | URL to track the order on the seller's site |

### Payment method [#payment-method]

Payment method details.

| Field          | Type   | Description                                                                                                                                                               |
| -------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `paypal`       | object | PayPal wallet payment details. See [PayPal payment](#paypal-payment).                                                                                                     |
| `paypal_guest` | object | Card payment details for guest checkout, returned only when the cart was completed with `payment_method.paypal_guest`. See [PayPal guest payment](#paypal-guest-payment). |

### Payment method option [#payment-method-option]

Available payment method for the cart.

| Field         | Type   | Description                                                           |
| ------------- | ------ | --------------------------------------------------------------------- |
| `type`        | string | Payment method type. See [Payment method type](#payment-method-type). |
| `description` | string | Human-readable description                                            |

### PayPal payment [#paypal-payment]

PayPal wallet payment details.

| Field             | Type   | Description                                                                                                           |
| ----------------- | ------ | --------------------------------------------------------------------------------------------------------------------- |
| `email_address`   | string | PayPal account email                                                                                                  |
| `account_id`      | string | PayPal account identifier                                                                                             |
| `name`            | object | Account holder name                                                                                                   |
| `name.given_name` | string | First name                                                                                                            |
| `name.surname`    | string | Last name                                                                                                             |
| `vault`           | object | Outcome of vault creation, returned only when vault with purchase was requested. See [Vault outcome](#vault-outcome). |

### PayPal guest payment [#paypal-guest-payment]

Card payment details for guest checkout, returned after a successful `paypal_guest` completion.

| Field             | Type   | Description                                                          |
| ----------------- | ------ | -------------------------------------------------------------------- |
| `email_address`   | string | Customer email address used for the payment                          |
| `name`            | object | Customer name                                                        |
| `name.given_name` | string | First name                                                           |
| `name.surname`    | string | Last name                                                            |
| `card`            | object | Masked card used for the payment. See [Payment card](#payment-card). |

### Vault request [#vault-request]

Requests a partner-owned vault artifact alongside a purchase. Set on `payment_method.paypal.vault` when creating or completing a cart.

| Field                            | Type    | Required | Description                                                                                                                                               |
| -------------------------------- | ------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `store_in_vault`                 | string  | Yes      | Controls when the payment source is stored in vault. Only `ON_COMPLETION` is supported: the vault artifact is created after the cart reaches `COMPLETED`. |
| `description`                    | string  | No       | Description shown to the customer during approval and in PayPal's payment token management tools.                                                         |
| `usage_pattern`                  | string  | No       | Expected billing pattern for the vaulted payment source, such as `UNSCHEDULED_POSTPAID` or `RECURRING_PREPAID`.                                           |
| `customer_type`                  | string  | No       | Whether the customer is a `CONSUMER` or a `BUSINESS`. Defaults to `CONSUMER`.                                                                             |
| `permit_multiple_payment_tokens` | boolean | No       | Allows creating more than one payment token for the same customer and seller combination. Defaults to `false`.                                            |

### Vault outcome [#vault-outcome]

Result of a vault-with-purchase request, returned under `payment_method.paypal.vault`.

| Field                  | Type   | Description                                                                                                                                              |
| ---------------------- | ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                   | string | PayPal-generated vault payment token identifier. The primary identifier for future token management operations. Present only when `status` is `VAULTED`. |
| `status`               | string | Vault outcome status. See [Vault status](#vault-status).                                                                                                 |
| `billing_agreement_id` | string | Legacy billing agreement identifier, returned only for approved legacy partners. Not intended for new integrations. Use `id` instead.                    |
| `links`                | array  | HATEOAS links for managing the saved payment token. See [Link](#link).                                                                                   |

### Resolution option [#resolution-option]

Resolution action available for a validation issue. Each resolution option describes an action the caller can take to address the issue.

| Field    | Type   | Description                                                                                                                 |
| -------- | ------ | --------------------------------------------------------------------------------------------------------------------------- |
| `action` | string | Resolution action to take. See [Resolution action values](#resolution-action-values) for the full list of possible actions. |

### Selected shipping option [#selected-shipping-option]

Shipping option selected by the customer or partner during update or complete.

| Field    | Type   | Description                                                                                                                   |
| -------- | ------ | ----------------------------------------------------------------------------------------------------------------------------- |
| `id`     | string | Unique shipping option identifier. Must match an `id` from the `shipping_options` array. Required when providing this object. |
| `label`  | string | Display name for the shipping option                                                                                          |
| `type`   | string | Shipping type. See [Shipping type](#shipping-type).                                                                           |
| `amount` | object | Shipping cost. See [Money](#money).                                                                                           |

### Shipping option [#shipping-option]

Available shipping method.

| Field      | Type    | Description                                         |
| ---------- | ------- | --------------------------------------------------- |
| `id`       | string  | Unique shipping option identifier                   |
| `label`    | string  | Display name (for example, `Free Shipping`)         |
| `type`     | string  | Shipping type. See [Shipping type](#shipping-type). |
| `amount`   | object  | Shipping cost. See [Money](#money).                 |
| `selected` | boolean | Whether this option is currently selected           |

### Validation issue [#validation-issue]

An issue found during cart validation. Validation issues indicate problems that prevent or may prevent cart completion. With multi-item carts, some items may succeed while others fail. Each validation issue includes an `item_id` to identify the affected item. Resolve all per-item issues by removing or replacing the problematic item before proceeding to checkout.

| Field                | Type   | Description                                                                                                                 |
| -------------------- | ------ | --------------------------------------------------------------------------------------------------------------------------- |
| `code`               | string | Issue code identifying the type of validation problem. Values include `INVENTORY_ISSUE`, `SHIPPING_ERROR`, `PAYMENT_ERROR`. |
| `type`               | string | Category of the issue. Values: `BUSINESS_RULE`, `INVALID_DATA`, `TECHNICAL`.                                                |
| `message`            | string | Developer-facing message describing the issue                                                                               |
| `user_message`       | string | Customer-facing message suitable for display in the UI                                                                      |
| `item_id`            | string | ID of the item associated with the issue. Use to identify which item in a multi-item cart has the problem.                  |
| `resolution_options` | array  | Suggested actions to resolve the issue. See [Resolution option](#resolution-option).                                        |

## Look up supported values for enumerated fields [#look-up-supported-values-for-enumerated-fields]

The following enumerations list the exact strings the API accepts or returns for each field in the Commerce Cart API.

### Card brand [#card-brand]

Credit or debit card brands.

| Value             | Description               |
| ----------------- | ------------------------- |
| `VISA`            | Visa card                 |
| `MASTERCARD`      | Mastercard                |
| `AMEX`            | American Express          |
| `DISCOVER`        | Discover card             |
| `JCB`             | JCB (Japan Credit Bureau) |
| `MAESTRO`         | Maestro                   |
| `DINERS`          | Diners Club               |
| `ELO`             | Elo (Brazil)              |
| `RUPAY`           | RuPay (India)             |
| `CHINA_UNION_PAY` | China UnionPay            |
| `UNKNOWN`         | Card brand not recognized |

> **Note:** This table includes the most common card brand values. The API can return additional card brand values not listed here, such as `HIPER`, `CB_NATIONALE`, `STAR`, `SWITCH`, `SOLO`, `CETELEM`, `COFIDIS`, `CONFIGOGA`, `ELECTRON`, `DELTA`, and `CARTE_BANCAIRE`. If you receive a brand not listed here, display it as returned and don't treat it as an error.

### Cart status [#cart-status]

Cart lifecycle status values.

| Value                   | Description                                                                                                                                                                                                             |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `CREATED`               | Cart created and ready for updates or payment.                                                                                                                                                                          |
| `APPROVED`              | The customer approved the cart and a payment method. The cart is ready for completion.                                                                                                                                  |
| `PAYER_ACTION_REQUIRED` | Customer action is required before checkout can continue. Redirect the customer to the `payer-action` URL in the response links array. Wait for the customer to complete authentication and approval before proceeding. |
| `INCOMPLETE`            | Cart created but is missing required information or has unresolved validation issues.                                                                                                                                   |
| `COMPLETED`             | Payment processed and order finalized. You cannot perform further operations.                                                                                                                                           |

### Payment method type [#payment-method-type]

Available payment method types.

| Value    | Description           |
| -------- | --------------------- |
| `PAYPAL` | PayPal wallet payment |

### Resolution action values [#resolution-action-values]

Actions available as resolution options for validation issues.

| Value                    | Description                                         |
| ------------------------ | --------------------------------------------------- |
| `MODIFY_CART`            | Modify cart contents to resolve the issue           |
| `UPDATE_ADDRESS`         | Update the shipping or billing address              |
| `USE_DIFFERENT_PAYMENT`  | Select a different payment method or funding source |
| `REMOVE_ITEM`            | Remove the problematic item from the cart           |
| `UPDATE_SHIPPING_METHOD` | Change the selected shipping method                 |
| `WAIT_FOR_RESTOCK`       | Wait for the item to be restocked                   |
| `CONTACT_SUPPORT`        | Contact customer support for assistance             |

> **Note:** Your integration needs to handle action values not listed here, for example by showing the customer a general message.

### Shipping type [#shipping-type]

Types of shipping options.

| Value                | Description                                                                                                                       |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `SHIPPING`           | Standard shipping                                                                                                                 |
| `PICKUP_IN_STORE`    | Pick up the order at a retail store location                                                                                      |
| `PICKUP_FROM_PERSON` | Pick up the order from a designated person                                                                                        |
| `PICKUP`             | **Deprecated.** Use `PICKUP_IN_STORE` or `PICKUP_FROM_PERSON` instead. Generic pickup option retained for backward compatibility. |

### Vault status [#vault-status]

Outcome of a vault-with-purchase request.

| Value     | Description                                                                                        |
| --------- | -------------------------------------------------------------------------------------------------- |
| `VAULTED` | Vault creation succeeded. The payment source is saved and `id` and `links` are returned.           |
| `FAILED`  | Vault creation was requested but could not be completed. The cart itself may still be `COMPLETED`. |

## Error codes [#error-codes]

Complete list of error codes returned by the Commerce Cart API.

| HTTP Code | Error                        | Description                                                                                           | Resolution                                                                                                                                                                       |
| --------- | ---------------------------- | ----------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `400`     | `INVALID_REQUEST`            | Request is not well formed, is syntactically incorrect, or violates schema                            | Check request body format, required fields, and data types. The `quantity` field needs to be a string.                                                                           |
| `401`     | `AUTHENTICATION_FAILURE`     | Authentication failed due to missing authorization header or invalid credentials                      | Verify your access token is valid and not expired. Check that the `Authorization` header is present and correctly formatted.                                                     |
| `403`     | `NOT_AUTHORIZED`             | Authorization failed due to insufficient permissions                                                  | Verify your access token is valid and not expired. Check that your account has required scopes.                                                                                  |
| `404`     | `RESOURCE_NOT_FOUND`         | The specified resource does not exist                                                                 | Verify the cart ID is correct. The cart might have expired or been deleted.                                                                                                      |
| `422`     | `UNPROCESSABLE_ENTITY`       | The requested action could not be performed, is semantically incorrect, or failed business validation | Check that items exist in the seller catalog. Verify the address is valid and serviceable. Ensure the cart is in the correct state for the operation.                            |
| `422`     | `MULTIPLE_PAYMENT_METHOD`    | More than one payment source was provided in `payment_method`                                         | Provide either `paypal` or `paypal_guest` in `payment_method`, not both.                                                                                                         |
| `422`     | `PAYMENT_METHOD_REQUIRED`    | The cart is `CREATED` (not yet `APPROVED`) and no payment source was provided in `payment_method`     | Provide either `paypal` or `paypal_guest` in `payment_method`. Not returned on an already-`APPROVED` cart, where an empty body defaults to the established PayPal wallet method. |
| `422`     | `INVALID_VAULT_ID`           | The `card_vault_id` is invalid or cannot be resolved                                                  | Verify the vaulted card token and retry, or vault the card again.                                                                                                                |
| `422`     | `PAYPAL_XO_APPROVAL_FAILURE` | The card issuer or network declined the guest payment                                                 | Ask the customer to retry with a different payment method.                                                                                                                       |
| `500`     | `INTERNAL_SERVER_ERROR`      | An internal server error occurred                                                                     | Retry the request with exponential backoff. If the error persists, contact PayPal support.                                                                                       |

### Error response format [#error-response-format]

All error responses follow this structure:

```json
{
  "name": "INVALID_REQUEST",
  "message": "Request is not well formed, is syntactically incorrect, or violates schema.",
  "debug_id": "a1b2c3d4e5f6g",
  "details": [
    {
      "field": "/items/0/quantity",
      "issue": "MISSING_REQUIRED_PARAMETER"
    }
  ]
}
```

| Field             | Type   | Description                                                                                                       |
| ----------------- | ------ | ----------------------------------------------------------------------------------------------------------------- |
| `name`            | string | Error identifier                                                                                                  |
| `message`         | string | Human-readable error description                                                                                  |
| `debug_id`        | string | Unique identifier for this error instance. Provide this value when contacting PayPal support for troubleshooting. |
| `details`         | array  | Specific field-level issues (when available)                                                                      |
| `details[].field` | string | JSON path to the problematic field                                                                                |
| `details[].issue` | string | Issue type identifier                                                                                             |

### Extended 422 error response [#extended-422-error-response]

For `422 UNPROCESSABLE_ENTITY` responses, the API may return an extended error structure where each entry in the `details` array includes a `business_context` with validation issues. Not every `422` includes `business_context`. Some entries carry only `issue`, `description`, and `field`. With multi-item carts, each detail entry identifies the affected item using `item_id`:

```json [expandable]
{
  "name": "UNPROCESSABLE_ENTITY",
  "message": "The requested action could not be performed.",
  "debug_id": "b2c3d4e5f6g7h",
  "details": [
    {
      "field": "/items/0/item_id",
      "issue": "INVENTORY_ISSUE",
      "business_context": {
        "item_id": "PAYPAL-ITEM-ID-1",
        "validation_issues": [
          {
            "code": "INVENTORY_ISSUE",
            "type": "BUSINESS_RULE",
            "message": "Item out of stock",
            "user_message": "This item is no longer available.",
            "item_id": "PAYPAL-ITEM-ID-1",
            "resolution_options": [
              {
                "action": "REMOVE_ITEM"
              },
              {
                "action": "WAIT_FOR_RESTOCK"
              }
            ]
          }
        ]
      }
    },
    {
      "field": "/items/1/item_id",
      "issue": "SHIPPING_ERROR",
      "business_context": {
        "item_id": "PAYPAL-ITEM-ID-2",
        "validation_issues": [
          {
            "code": "SHIPPING_ERROR",
            "type": "BUSINESS_RULE",
            "message": "Item cannot be shipped to address",
            "user_message": "This item cannot be shipped to the selected address.",
            "item_id": "PAYPAL-ITEM-ID-2",
            "resolution_options": [
              {
                "action": "UPDATE_ADDRESS"
              },
              {
                "action": "REMOVE_ITEM"
              }
            ]
          }
        ]
      }
    }
  ]
}
```

| Field                                          | Type   | Description                                                                         |
| ---------------------------------------------- | ------ | ----------------------------------------------------------------------------------- |
| `details[].business_context`                   | object | Additional business context for this specific validation failure                    |
| `details[].business_context.item_id`           | string | The item ID associated with the error                                               |
| `details[].business_context.validation_issues` | array  | Detailed validation issues for the item. See [Validation issue](#validation-issue). |

For `paypal_guest` completions, a `422` may instead list one entry per missing field required by the guest payment flow, such as `SECURITY_CODE_REQUIRED`, `NAME_REQUIRED`, `EMAIL_ADDRESS_REQUIRED`, `PHONE_NUMBER_REQUIRED`, `SHIPPING_ADDRESS_REQUIRED`, or `BILLING_ADDRESS_REQUIRED`, each with a `field` pointing to where to supply it:

```json [expandable]
{
  "name": "UNPROCESSABLE_ENTITY",
  "message": "The requested action could not be performed, semantically incorrect, or failed business validation.",
  "debug_id": "90bff07028f7f",
  "details": [
    {
      "issue": "SECURITY_CODE_REQUIRED",
      "description": "The card security code is required to complete the cart.",
      "field": "payment_method/paypal_guest/security_code"
    },
    {
      "issue": "NAME_REQUIRED",
      "description": "The customer name is required to complete the cart.",
      "field": "payment_method/paypal_guest/name"
    },
    {
      "issue": "EMAIL_ADDRESS_REQUIRED",
      "description": "The customer email address is required to complete the cart.",
      "field": "payment_method/paypal_guest/email_address"
    },
    {
      "issue": "PHONE_NUMBER_REQUIRED",
      "description": "The customer phone number is required to complete the cart.",
      "field": "payment_method/paypal_guest/phone"
    },
    {
      "issue": "BILLING_ADDRESS_REQUIRED",
      "description": "The customer billing address is required to complete the cart.",
      "field": "payment_method/paypal_guest/billing_address"
    }
  ]
}
```

Resolve missing address fields by calling Update a cart, then retry `/complete`. Resolve other missing fields by resubmitting `/complete` with the field included under `payment_method.paypal_guest`.

## See also [#see-also]

* **[How the Commerce Cart API supports AI-powered shopping carts](/api/rest/integration/commerce-cart-api):** High-level introduction
* **[Build your first cart and payment with the Commerce Cart API](/api/rest/integration/commerce-cart-api/quick-start):** Create your first cart and complete a test payment
* **[PayPal Authentication](/api/rest/authentication):** OAuth 2.0 setup
* **[PayPal Security Guidelines](/api/rest/reference/info-security-guidelines):** Best practices for secure API integration

## Legal notices [#legal-notices]

Review the following legal notices that apply when using the Commerce Cart API.

### Fees and pricing [#fees-and-pricing]

Standard PayPal merchant fees apply to Commerce Cart API transactions. For current pricing information, see [PayPal merchant fees](https://www.paypal.com/us/webapps/mpp/merchant-fees).

### Regional availability [#regional-availability]

The Commerce Cart API is available in supported regions only. Contact your PayPal account representative to confirm availability in your target markets.

### Legal agreements [#legal-agreements]

By using the Commerce Cart API, you agree to the [PayPal User Agreement](https://www.paypal.com/us/legalhub/useragreement-full) and [Developer Agreement](https://www.paypal.com/us/legalhub/paypal/xdeveloper-full?locale.x=en_US). Review the [Privacy Statement](https://www.paypal.com/us/legalhub/privacy-full) for data handling practices.

## Changelog [#changelog]

| Date              | Version | Changes                                                                                                                                   |
| ----------------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| August 28, 2026   | 1.3     | Documented card payments with guest checkout through `paypal_guest` and vault with purchase through `payment_method.paypal.vault`.        |
| May 12, 2026      | 1.2     | Added multi-item cart support: full item replacement on update, per-item validation issues and extended 422 errors, multi-item examples   |
| February 25, 2026 | 1.1     | Added billing\_address, validation\_issues, selected\_shipping\_option, extended error structures, expanded enumerations, corrected typos |
| February 9, 2026  | 1.0     | Initial documentation release                                                                                                             |
