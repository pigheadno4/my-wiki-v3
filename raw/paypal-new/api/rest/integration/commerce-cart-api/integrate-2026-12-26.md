<!-- Source URL: https://developer.paypal.com/api/rest/integration/commerce-cart-api/integrate.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate the Commerce Cart API to build AI-powered shopping carts
description: Create, update and complete shopping carts for AI agents and LLM
  applications with the Commerce Cart API, with cURL and JavaScript examples.
---

# Integrate the Commerce Cart API to build AI-powered shopping carts (/api/rest/integration/commerce-cart-api/integrate)



Follow this guide for a complete implementation of the Commerce Cart API for AI agents and LLM applications. After completing this guide, you should be able to create shopping carts, manage cart updates, and process payments on behalf of your customers.

This guide covers all four Commerce Cart API endpoints: creating carts, retrieving cart details, updating cart information, and completing payments. For a conceptual explanation of how the API works, see the Commerce Cart [Overview](/api/rest/integration/commerce-cart-api/). If you want to test a basic flow first, start with the [Quick start guide](/api/rest/integration/commerce-cart-api/quick-start).

## Prerequisites [#prerequisites]

Before you begin, make sure you have the following:

* A PayPal partner account with Commerce Cart API access enabled
* OAuth 2.0 client ID and secret from the [PayPal Developer Dashboard](https://developer.paypal.com/dashboard/applications/sandbox)
* Access to the Commerce Cart API scopes (your PayPal account representative enables this)
* A connected seller storefront in the sandbox environment
* A development environment that can make HTTPS requests

### Technical requirements [#technical-requirements]

* Use an application that supports TLS 1.2 or higher
* You need the ability to store and manage OAuth access tokens
* Your system should handle JSON request and response payloads
* Network connectivity to PayPal API endpoints

### API access and scopes [#api-access-and-scopes]

The Commerce Cart API requires specific OAuth scopes. Contact your PayPal account representative to enable these scopes for your application:

* `https://uri.paypal.com/services/commerce/carts/readwrite` - Standard cart operations
* `https://uri.paypal.com/services/commerce/carts/firstparty-readwrite` - First-party integration operations

## Authentication [#authentication]

The Commerce Cart API uses OAuth 2.0 for authentication. Before making any API calls, obtain an access token by exchanging your client credentials.

Access tokens expire after 32,400 seconds (9 hours), as indicated by the `expires_in` value in the token response. You need to set up your application to request a new token when the current one expires. Store tokens securely and do not expose them in client-side code.

### Get an access token [#get-an-access-token]

Exchange your client ID and secret for an access token.

```bash
curl -X POST https://api-m.sandbox.paypal.com/v1/oauth2/token \
  -u "YOUR-CLIENT-ID:YOUR-CLIENT-SECRET" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=client_credentials"
```

#### JavaScript example: get an access token [#javascript-example-get-an-access-token]

This example wraps the OAuth token request in a `getAccessToken` helper. It encodes your client ID and secret, requests a token, and returns the `access_token` value. Later examples in this guide take that token as an `accessToken` argument.

```javascript [expandable]
const axios = require('axios');

async function getAccessToken(clientId, clientSecret) {
  const auth = Buffer.from(`${clientId}:${clientSecret}`).toString('base64');

  try {
    const response = await axios.post(
      'https://api-m.sandbox.paypal.com/v1/oauth2/token',
      'grant_type=client_credentials',
      {
        headers: {
          'Authorization': `Basic ${auth}`,
          'Content-Type': 'application/x-www-form-urlencoded'
        }
      }
    );

    return response.data.access_token;
  } catch (error) {
    console.error('Authentication failed:', error.response?.data || error.message);
    throw error;
  }
}
```

### Sample response [#sample-response]

```json
{
  "access_token": "A21AAJ7mOYgl5thQe6qWqiVnvPxkBd...",
  "token_type": "Bearer",
  "expires_in": 32400
}
```

Include this token in the `Authorization` header for all subsequent requests: `Authorization: Bearer YOUR-ACCESS-TOKEN`

## Multi-item carts [#multi-item-carts]

The Commerce Cart API supports carts with multiple items. If your integration currently creates a separate cart for each item, review the following changes to support a unified checkout with combined shipping and a single payment.

| Area                  | Buy Now (single item)                  | Add to Cart (multi-item)                                                                                                                                                                 |
| --------------------- | -------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Cart creation**     | Create cart on single item             | Collect all items first, then create a single cart.                                                                                                                                      |
| **Cart updates**      | Update quantity, address, and shipping | Send the full item list on each update to replace or remove items, change quantities. Also update address and shipping.                                                                  |
| **Error handling**    | Single cart-level error                | One validation issue per failing item, each with an `item_id`. Resolve all validation issues on incomplete carts, or `422` error responses, before checkout.                             |
| **Conversation flow** | Create cart on single item             | Offer **Add to Cart** instead of **Buy Now**. Collect items locally until the customer wants to view the cart or checkout, then create the cart with PayPal and handle errors if raised. |
| **Seller support**    | All sellers                            | Check the seller's store configuration to verify multi-item cart support.                                                                                                                |

## Handle cart statuses [#handle-cart-statuses]

Your integration should handle these statuses:

| Status                  | Agent action                                                                                                 |
| ----------------------- | ------------------------------------------------------------------------------------------------------------ |
| `CREATED`               | Update shipping, billing, or call the [Complete a cart payment](#complete-a-cart-payment) endpoint.          |
| `APPROVED`              | Call the [Complete a cart payment](#complete-a-cart-payment) endpoint.                                       |
| `PAYER_ACTION_REQUIRED` | Extract the `payer-action` HATEOAS link from the response links array and redirect the customer to that URL. |
| `INCOMPLETE`            | Supply the missing fields and resolve any validation issues before proceeding to payment.                    |
| `COMPLETED`             | Store the confirmation details for customer service.                                                         |

For a description of each status, see [Cart lifecycle](/api/rest/integration/commerce-cart-api#cart-lifecycle) in the Overview.

## Create a cart [#create-a-cart]

Creating a cart is the first step in the checkout flow. Your AI agent collects all items the customer wants to purchase, then sends them in a single request to the Create a cart endpoint. The API contacts the seller's storefront to verify item availability and calculate pricing.

### What you'll do [#what-youll-do]

Create a new commerce cart with selected items from a seller storefront by calling the following endpoint.

```bash
POST /v1/commerce/carts
```

### Request headers [#request-headers]

| Header              | Required | Description                                                                                                                                                                                                                            |
| ------------------- | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Authorization`     | Yes      | Bearer token from OAuth authentication. Format: `Bearer YOUR-ACCESS-TOKEN`                                                                                                                                                             |
| `Content-Type`      | Yes      | Must be `application/json`                                                                                                                                                                                                             |
| `PayPal-Request-Id` | No       | Unique ID for idempotent requests. Prevents duplicate carts on retry. If you send the same ID again within 72 hours, the API returns HTTP `200` with the existing cart instead of creating a duplicate. A new cart returns HTTP `201`. |

### Request body [#request-body]

Only `items` is required. For every field, including `customer`, `payment_method`, and the address subfields, see [Create a cart](/api/rest/integration/commerce-cart-api/reference#create-a-cart) in the API reference.

**Required**

* `items`: Array of items to add to the cart. Each item needs an `item_id`, the PayPal item ID from the seller's catalog, and a `quantity`, as a string.

**Common optional fields**

* `shipping_address`: Customer's shipping address. Provide it at creation or add it later through Update. If you send it, include `address_line_1`, `admin_area_2`, `admin_area_1`, `postal_code`, and `country_code`.
* `billing_address`: Customer's billing address. Fully supported at cart creation. If you send it, include `address_line_1`, `admin_area_2`, `admin_area_1`, `postal_code`, and `country_code`.
* `payment_method.paypal.vault`: Requests a partner-owned vault artifact alongside this purchase. See [Vault with purchase](#vault-with-purchase).

### Code sample [#code-sample]

Create a cart with two items: a quantity of 2 for the first item and 1 for the second.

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
    ]
  }'
```

#### JavaScript example: create a cart [#javascript-example-create-a-cart]

This example wraps the Create a cart call in a `createCart` helper. It sends the item list, logs the new cart ID, and shows how to handle `400`, `401`, and `422` errors. The sample test workflow uses this helper.

```javascript [expandable]
const axios = require('axios');

async function createCart(accessToken, items) {
  try {
    const response = await axios.post(
      'https://api-m.sandbox.paypal.com/v1/commerce/carts',
      { items },
      {
        headers: {
          'Authorization': `Bearer ${accessToken}`,
          'Content-Type': 'application/json'
        }
      }
    );

    console.log('Cart created:', response.data.id);
    return response.data;
  } catch (error) {
    if (error.response?.status === 401) {
      console.error('Authentication failed:', error.response.data);
    } else if (error.response?.status === 400) {
      console.error('Invalid request:', error.response.data);
    } else if (error.response?.status === 422) {
      console.error('Item not found or unavailable:', error.response.data);
    } else {
      console.error('Cart creation failed:', error.message);
    }
    throw error;
  }
}

// Usage example - create a cart with two items
const items = [
  { item_id: 'PAYPAL-ITEM-ID-1', quantity: '2' },
  { item_id: 'PAYPAL-ITEM-ID-2', quantity: '1' }
];

createCart(accessToken, items)
  .then(cart => console.log('Cart total:', cart.total_amount.value))
  .catch(err => console.error('Error:', err));
```

### Sample response [#sample-response-1]

A successful request returns HTTP `201 CREATED` for a new cart, or HTTP `200 OK` if the same `PayPal-Request-Id` was used in a previous request (idempotent retry). Item `tax_amount` is per unit: the cart `tax_amount` is the sum of each item's tax multiplied by its quantity.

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

### Response fields [#response-fields]

| Field                      | Type   | Description                                                                                                                                            |
| -------------------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `id`                       | string | Unique cart identifier. Use this value for all subsequent operations.                                                                                  |
| `status`                   | string | Cart status. See [Cart lifecycle](/api/rest/integration/commerce-cart-api#cart-lifecycle) for all possible values.                                     |
| `merchant_domain`          | string | Domain of the seller's storefront.                                                                                                                     |
| `payment_method_options`   | array  | Available payment methods for this cart.                                                                                                               |
| `total_amount`             | object | Total cart amount including items and taxes.                                                                                                           |
| `tax_amount`               | object | Total tax amount for the cart.                                                                                                                         |
| `items`                    | array  | Items in the cart with calculated pricing.                                                                                                             |
| `billing_address`          | object | Customer's billing address, if provided.                                                                                                               |
| `shipping_amount`          | object | Shipping cost. Conditionally populated depending on the seller configuration.                                                                          |
| `discount_amount`          | object | Discount applied. Conditionally populated depending on the seller.                                                                                     |
| `subtotal_amount`          | object | Subtotal before tax and shipping. Conditionally populated.                                                                                             |
| `shipping_discount_amount` | object | Shipping discount. Conditionally populated.                                                                                                            |
| `handling_amount`          | object | Handling charges. Conditionally populated.                                                                                                             |
| `insurance_amount`         | object | Insurance charges. Conditionally populated.                                                                                                            |
| `custom_charges_amount`    | object | Custom charges from the seller. Conditionally populated.                                                                                               |
| `validation_issues`        | array  | Array of validation issues found during cart creation. Critical for AI agents to handle partial failures. See [Validation issues](#validation-issues). |
| `create_time`              | string | ISO 8601 timestamp when the cart was created.                                                                                                          |
| `update_time`              | string | ISO 8601 timestamp of the last update.                                                                                                                 |
| `links`                    | array  | HATEOAS links for available operations.                                                                                                                |

### Error responses [#error-responses]

| HTTP Code | Error                    | Description                                                                      |
| --------- | ------------------------ | -------------------------------------------------------------------------------- |
| `400`     | `INVALID_REQUEST`        | Request format is incorrect or required fields are missing                       |
| `401`     | `AUTHENTICATION_FAILURE` | Authentication failed due to missing authorization header or invalid credentials |
| `403`     | `NOT_AUTHORIZED`         | Authenticated but not authorized for this operation                              |
| `404`     | `RESOURCE_NOT_FOUND`     | Specified resource does not exist                                                |
| `422`     | `UNPROCESSABLE_ENTITY`   | Business validation failed or item not found                                     |
| `500`     | `INTERNAL_SERVER_ERROR`  | Unexpected server error. Retry with exponential backoff.                         |

### What's next [#whats-next]

Save the cart `id` value. You will use it for all subsequent operations: retrieving cart details, updating the cart, and completing payment.

> **Note:** If the cart status is `INCOMPLETE`, check the `validation_issues` array for missing required fields or item-level issues. Resolve all issues through the Update a cart endpoint before proceeding. See [Validation issues](#validation-issues).

## Get cart details [#get-cart-details]

Use this endpoint to retrieve the current state of a cart. This is useful for showing customers their cart contents, checking available shipping options, or verifying cart status before completing payment.

### What you'll do [#what-youll-do-1]

Retrieve the current state of a cart, including items, totals, and available options, by calling the following endpoint.

```bash
GET /v1/commerce/carts/{cart_id}
```

### Path parameters [#path-parameters]

| Parameter | Required | Description                                                   |
| --------- | -------- | ------------------------------------------------------------- |
| `cart_id` | Yes      | The unique cart identifier returned when the cart was created |

### Request headers [#request-headers-1]

| Header          | Required | Description                            |
| --------------- | -------- | -------------------------------------- |
| `Authorization` | Yes      | Bearer token from OAuth authentication |

### Code sample [#code-sample-1]

Retrieve the current state of a cart by its ID.

```bash
curl -X GET https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T \
  -H "Authorization: Bearer YOUR-ACCESS-TOKEN"
```

#### JavaScript example: get cart details [#javascript-example-get-cart-details]

This example wraps the Get cart details call in a `getCartDetails` helper. It returns the cart, logs its status, and handles `401` and `404` errors. The sample test workflow uses this helper.

```javascript [expandable]
const axios = require('axios');

async function getCartDetails(accessToken, cartId) {
  try {
    const response = await axios.get(
      `https://api-m.sandbox.paypal.com/v1/commerce/carts/${cartId}`,
      {
        headers: {
          'Authorization': `Bearer ${accessToken}`,
        }
      }
    );

    console.log('Cart status:', response.data.status);
    return response.data;
  } catch (error) {
    if (error.response?.status === 401) {
      console.error('Authentication failed - check credentials');
    } else if (error.response?.status === 404) {
      console.error('Cart not found:', cartId);
    } else {
      console.error('Failed to get cart:', error.message);
    }
    throw error;
  }
}
```

### Sample response [#sample-response-2]

A successful request returns HTTP `200 OK` with the current cart details. This example shows a cart in `APPROVED` status, where the customer has already selected a PayPal wallet payment method and a shipping option. Item `tax_amount` is per unit: the cart `tax_amount` is the sum of each item's tax multiplied by its quantity.

```json [expandable]
{
  "id": "5O190127TN364715T",
  "status": "APPROVED",
  "merchant_domain": "storefront.com",
  "payment_method": {
    "paypal": {
      "email_address": "customer@example.com",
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
    "value": "22.00",
    "currency_code": "USD"
  },
  "tax_amount": {
    "value": "2.00",
    "currency_code": "USD"
  },
  "items": [
    {
      "item_id": "PAYPAL-ITEM-ID",
      "quantity": "2",
      "tax_amount": {
        "value": "1.00",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "10.00",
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

### Response fields [#response-fields-1]

The response includes all fields from the Create a cart response, plus:

| Field               | Type   | Description                                                                       |
| ------------------- | ------ | --------------------------------------------------------------------------------- |
| `shipping_address`  | object | Customer's shipping address if set.                                               |
| `billing_address`   | object | Customer's billing address if set.                                                |
| `shipping_options`  | array  | Available shipping options with pricing. One option has `"selected": true`.       |
| `validation_issues` | array  | Any validation issues with the cart. See [Validation issues](#validation-issues). |

### Error responses [#error-responses-1]

| HTTP Code | Error                    | Description                                                                      |
| --------- | ------------------------ | -------------------------------------------------------------------------------- |
| `401`     | `AUTHENTICATION_FAILURE` | Authentication failed due to missing authorization header or invalid credentials |
| `403`     | `NOT_AUTHORIZED`         | Authenticated but not authorized for this operation                              |
| `404`     | `RESOURCE_NOT_FOUND`     | Cart not found                                                                   |
| `500`     | `INTERNAL_SERVER_ERROR`  | Unexpected server error                                                          |

### What's next [#whats-next-1]

Review the cart details with your customer. Check the `status` field to determine the next step:

* **`CREATED`:** Cart is ready. Update it if needed, or proceed to Complete a cart payment.
* **`APPROVED`:** The customer approved the cart and a payment method. The cart is ready for completion. Proceed to call `/complete`.
* **`INCOMPLETE`:** Required information is missing or there are unresolved validation issues. Check `validation_issues` and resolve through Update a cart.
* **`PAYER_ACTION_REQUIRED`:** The customer needs to take an action. Find the `payer-action` HATEOAS link in the response links array and redirect the customer to that URL to authenticate and approve the payment.

## Update a cart [#update-a-cart]

Use this endpoint to modify cart details during the checkout flow. Common updates include changing the item list, setting the shipping address, billing address, or selecting a shipping option. When updating items, send the complete item list in each request. The API replaces the entire item list with what you provide.

### What you'll do [#what-youll-do-2]

Update cart details, including items, shipping address, billing address, or shipping option selection, by calling the following endpoint.

```bash
POST /v1/commerce/carts/{cart_id}/update
```

When updating items, send the complete item list in each request. The API replaces the entire item list with what you provide.

### Path parameters [#path-parameters-1]

| Parameter | Required | Description                |
| --------- | -------- | -------------------------- |
| `cart_id` | Yes      | The unique cart identifier |

### Request headers [#request-headers-2]

| Header          | Required | Description                                                                |
| --------------- | -------- | -------------------------------------------------------------------------- |
| `Authorization` | Yes      | Bearer token from OAuth authentication. Format: `Bearer YOUR-ACCESS-TOKEN` |
| `Content-Type`  | Yes      | Must be `application/json`                                                 |

### Request body [#request-body-1]

All fields are optional. Include only the fields you want to update. For every field, see [Update a cart](/api/rest/integration/commerce-cart-api/reference#update-a-cart) in the API reference.

**Common fields**

* `items`: Full replacement list of items. Send the complete item list. Items not included are removed from the cart. To add an item, include it alongside existing items. To remove an item, omit it from the list. Each item needs an `item_id` and a `quantity`, as a string.
* `shipping_address`: New shipping address for the order. If you update it, include `address_line_1`, `admin_area_2`, `admin_area_1`, `postal_code`, and `country_code`. `address_line_2` is optional.
* `billing_address`: Customer's billing address. If you update it, include `address_line_1`.
* `selected_shipping_option`: Selects a shipping option from the `shipping_options` array. The `id` is required. `label` and `amount` are optional.
* `customer`: Customer details.

### Code sample [#code-sample-2]

Set the shipping and billing addresses for an existing cart.

```bash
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
    },
    "billing_address": {
      "address_line_1": "500 Hillside Street",
      "admin_area_2": "San Jose",
      "admin_area_1": "CA",
      "postal_code": "95131",
      "country_code": "US"
    },
    "selected_shipping_option": {
      "id": "STORE00020203"
    }
  }'
```

#### JavaScript example: update a cart [#javascript-example-update-a-cart]

This example wraps the Update a cart call in an `updateCart` helper. The usage examples show two common updates: setting the shipping address and shipping option, and replacing the item list. The helper handles `401`, `404`, and `422` errors. The sample test workflow uses this helper.

```javascript [expandable]
const axios = require('axios');

async function updateCart(accessToken, cartId, updates) {
  try {
    const response = await axios.post(
      `https://api-m.sandbox.paypal.com/v1/commerce/carts/${cartId}/update`,
      updates,
      {
        headers: {
          'Authorization': `Bearer ${accessToken}`,
          'Content-Type': 'application/json',
        }
      }
    );

    console.log('Cart updated:', response.data.update_time);
    return response.data;
  } catch (error) {
    if (error.response?.status === 401) {
      console.error('Authentication failed:', error.response.data);
    } else if (error.response?.status === 404) {
      console.error('Cart not found:', cartId);
    } else if (error.response?.status === 422) {
      console.error('Invalid address or update not allowed:', error.response.data);
    } else {
      console.error('Cart update failed:', error.message);
    }
    throw error;
  }
}

// Usage example - update shipping address and select shipping option
const addressUpdates = {
  shipping_address: {
    address_line_1: '500 Hillside Street',
    address_line_2: '#100',
    admin_area_2: 'San Jose',
    admin_area_1: 'CA',
    postal_code: '95131',
    country_code: 'US'
  },
  selected_shipping_option: {
    id: 'STORE00020203'
  }
};

updateCart(accessToken, '5O190127TN364715T', addressUpdates)
  .then(cart => console.log('Updated total:', cart.total_amount.value));

// Usage example - replace item list (add a third item, keep existing two)
const itemUpdates = {
  items: [
    { item_id: 'PAYPAL-ITEM-ID-1', quantity: '2' },
    { item_id: 'PAYPAL-ITEM-ID-2', quantity: '1' },
    { item_id: 'PAYPAL-ITEM-ID-3', quantity: '1' }
  ]
};

updateCart(accessToken, '5O190127TN364715T', itemUpdates)
  .then(cart => console.log('Items in cart:', cart.items.length));
```

### Sample response [#sample-response-3]

A successful request returns HTTP `200 OK` with the recalculated cart, reflecting the shipping address, billing address, and shipping option set in the request. Item `tax_amount` is per unit: the cart `tax_amount` is the sum of each item's tax multiplied by its quantity.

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
  "billing_address": {
    "address_line_1": "500 Hillside Street",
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
  "update_time": "2025-06-01T23:20:49Z",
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

### Response fields after update [#response-fields-after-update]

| Field               | Type   | Description                                                                                                          |
| ------------------- | ------ | -------------------------------------------------------------------------------------------------------------------- |
| `items`             | array  | Updated list of items in the cart with recalculated pricing. Reflects the full replacement list sent in the request. |
| `payment_method`    | object | Available payment method details.                                                                                    |
| `billing_address`   | object | Customer's billing address if set.                                                                                   |
| `validation_issues` | array  | Any validation issues with the updated cart. See [Validation issues](#validation-issues).                            |
| `update_time`       | string | Updated timestamp reflecting the modification.                                                                       |

### Error responses [#error-responses-2]

| HTTP Code | Error                    | Description                                                                                        |
| --------- | ------------------------ | -------------------------------------------------------------------------------------------------- |
| `401`     | `AUTHENTICATION_FAILURE` | Authentication failed due to missing authorization header or invalid credentials                   |
| `403`     | `NOT_AUTHORIZED`         | Authenticated but not authorized for this operation                                                |
| `404`     | `RESOURCE_NOT_FOUND`     | Cart not found                                                                                     |
| `422`     | `UNPROCESSABLE_ENTITY`   | Request format is incorrect, address is invalid, or update isn't allowed in the current cart state |
| `500`     | `INTERNAL_SERVER_ERROR`  | Unexpected server error                                                                            |

### What's next [#whats-next-2]

After updating the cart, verify the totals have recalculated correctly. Check `validation_issues` for any per-item issues. Resolve all issues before proceeding. If the cart status is `CREATED` and there are no unresolved validation issues, proceed to Complete a cart payment.

## Complete a cart payment [#complete-a-cart-payment]

This endpoint completes the purchase by processing the payment and creating an order with the seller. After completion, the cart status changes to `COMPLETED` and you cannot make further modifications.

If the cart status is already `APPROVED`, the customer has already established a PayPal wallet payment method during approval, so you can omit `payment_method` entirely. If the cart status is `CREATED`, provide exactly one payment source in `payment_method`: `paypal` for a PayPal wallet payment, or `paypal_guest` for a card payment with guest checkout. Supplying both returns a `422 MULTIPLE_PAYMENT_METHOD` error. Supplying neither on a `CREATED` cart returns a `422 PAYMENT_METHOD_REQUIRED` error.

> **Important:** Before calling `/complete`, verify the cart status and ensure there are no unresolved validation issues. The cart status needs to be `CREATED` or `APPROVED`. If the status is `INCOMPLETE`, resolve all per-item validation issues and supply any missing fields first. Do not attempt checkout on an incomplete cart. If the status is `PAYER_ACTION_REQUIRED`, redirect the customer to the `payer-action` link in the response to authenticate and approve the payment.

### What you'll do [#what-youll-do-3]

Process a payment and finalize the purchase by calling the following endpoint.

```bash
POST /v1/commerce/carts/{cart_id}/complete
```

### Path parameters [#path-parameters-2]

| Parameter | Required | Description                |
| --------- | -------- | -------------------------- |
| `cart_id` | Yes      | The unique cart identifier |

### Request headers [#request-headers-3]

| Header              | Required | Description                                                                                                                                                                                                     |
| ------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Authorization`     | Yes      | Bearer token from OAuth authentication. Format: `Bearer YOUR-ACCESS-TOKEN`                                                                                                                                      |
| `Content-Type`      | Yes      | Must be `application/json`                                                                                                                                                                                      |
| `PayPal-Request-Id` | No       | Unique ID for idempotent requests. If you retry with the same ID within 72 hours, the API returns HTTP `200` with the original response instead of processing the payment again. Use a new ID for each payment. |

### Request body [#request-body-2]

On a cart that's already `APPROVED`, an empty object `{}` completes payment using the PayPal wallet method the customer already established during approval. On a `CREATED` cart, you need to supply a `payment_method`. An empty object returns a `422 PAYMENT_METHOD_REQUIRED` error. Include a request body to specify a guest checkout or request vaulting.

| Field                                       | Type   | Required                         | Description                                                                                                                                                                                                                       |
| ------------------------------------------- | ------ | -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `payment_method.paypal.vault`               | object | No                               | Requests a partner-owned vault artifact alongside this purchase. See [Vault with purchase](#vault-with-purchase).                                                                                                                 |
| `payment_method.paypal_guest`               | object | No                               | Completes payment with a vaulted card as a PayPal guest, without requiring the customer to have a PayPal account. Only valid on this endpoint. The API ignores this object when it shows up in a call to create or update a cart. |
| `payment_method.paypal_guest.card_vault_id` | string | Yes (if `paypal_guest` provided) | Vaulted card token obtained from the PayPal Card Vaulting API.                                                                                                                                                                    |
| `payment_method.paypal_guest.security_code` | string | No                               | Card security code (3–4 digits). PayPal may require this depending on network and risk context.                                                                                                                                   |

To select or change a shipping option, call [Update a cart](#update-a-cart). The Complete a cart payment request doesn't accept `selected_shipping_option`.

> **Note:** If PayPal needs additional information to process a `paypal_guest` payment, such as a missing security code, name, phone number, or address, the API returns a `422` with one issue per missing field. Provide the missing address fields through Update cart, then retry. Provide other missing fields by resubmitting `/complete` with the field included under `payment_method.paypal_guest`.

### Complete a cart payment using a default funding option [#complete-a-cart-payment-using-a-default-funding-option]

Complete payment on an already-`APPROVED` cart using the default funding option, with an empty request body.

```bash
curl -X POST https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/complete \
  -H "Authorization: Bearer YOUR-ACCESS-TOKEN" \
  -H "Content-Type: application/json" \
  -d '{}'
```

#### JavaScript example: complete a payment [#javascript-example-complete-a-payment]

This example wraps the Complete a cart payment call in a `completePayment` helper. It accepts an optional `PayPal-Request-Id` so you can retry a payment safely, logs the order number on success, and handles `401`, `403`, `404`, and `422` errors, including per-item validation issues. The sample test workflow uses this helper.

```javascript [expandable]
const axios = require('axios');

async function completePayment(accessToken, cartId, options = {}, requestId) {
  try {
    const response = await axios.post(
      `https://api-m.sandbox.paypal.com/v1/commerce/carts/${cartId}/complete`,
      options,
      {
        headers: {
          'Authorization': `Bearer ${accessToken}`,
          'Content-Type': 'application/json',
          // Optional. Send the same value when you retry this payment.
          ...(requestId && { 'PayPal-Request-Id': requestId }),
        }
      }
    );

    const cart = response.data;
    console.log('Payment completed!');
    console.log('Order number:', cart.payment_confirmation.merchant_order_number);
    return cart;
  } catch (error) {
    if (error.response?.status === 401) {
      console.error('Authentication failed:', error.response.data);
    } else if (error.response?.status === 404) {
      console.error('Cart not found:', cartId);
    } else if (error.response?.status === 422) {
      const data = error.response.data;
      if (Array.isArray(data.details)) {
        for (const detail of data.details) {
          if (detail.business_context?.validation_issues) {
            const itemId = detail.business_context.item_id || 'cart-level';
            console.error(`Issues for ${itemId}:`, detail.business_context.validation_issues);
          } else {
            console.error(`Payment failed: ${detail.issue} at ${detail.field}: ${detail.description}`);
          }
        }
      } else {
        console.error('Payment failed - cart may be incomplete:', data);
      }
    } else if (error.response?.status === 403) {
      console.error('Payment not authorized:', error.response.data);
    } else {
      console.error('Payment completion failed:', error.message);
    }
    throw error;
  }
}

// Usage example - complete with default funding
completePayment(accessToken, '5O190127TN364715T')
  .then(cart => {
    console.log('Status:', cart.status);
    console.log('Thank you page:', cart.payment_confirmation.thank_you_page);
    console.log('Tracking page:', cart.payment_confirmation.order_tracking_page);
  });
```

### Sample response [#sample-response-4]

Item `tax_amount` is per unit: the cart `tax_amount` is the sum of each item's tax multiplied by its quantity.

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
  "items": [
    {
      "item_id": "PAYPAL-ITEM-ID",
      "quantity": "2",
      "tax_amount": {
        "value": "1.00",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "10.00",
        "currency_code": "USD"
      }
    }
  ],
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

### Complete a cart payment by using a card with guest checkout [#complete-a-cart-payment-by-using-a-card-with-guest-checkout]

Complete a payment using a card with guest checkout by passing a `paypal_guest` object instead of the default PayPal wallet funding.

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

### Sample response [#sample-response-5]

Item `tax_amount` is per unit: the cart `tax_amount` is the sum of each item's tax multiplied by its quantity.

```json [expandable]
{
  "id": "5O190127TN364715T",
  "status": "COMPLETED",
  "merchant_domain": "storefront.com",
  "payment_method": {
    "paypal_guest": {
      "email_address": "guest@example.com",
      "name": {
        "given_name": "John",
        "surname": "Doe"
      },
      "card": {
        "last_digits": "0302",
        "brand": "VISA"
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
  "items": [
    {
      "item_id": "PAYPAL-ITEM-ID",
      "quantity": "2",
      "tax_amount": {
        "value": "1.00",
        "currency_code": "USD"
      },
      "unit_amount": {
        "value": "10.00",
        "currency_code": "USD"
      }
    }
  ],
  "payment_confirmation": {
    "merchant_order_number": "ORDER_NUMBER-123456",
    "thank_you_page": "https://storefront.com/thank-you/ORDER_NUMBER-123456",
    "order_tracking_page": "https://storefront.com/track/ORDER_NUMBER-123456"
  },
  "create_time": "2025-09-12T21:20:49Z",
  "update_time": "2025-09-12T21:20:49Z",
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    }
  ]
}
```

### Response fields for completed payment [#response-fields-for-completed-payment]

| Field                                        | Type   | Description                                                                                                            |
| -------------------------------------------- | ------ | ---------------------------------------------------------------------------------------------------------------------- |
| `status`                                     | string | `COMPLETED` indicates successful payment processing.                                                                   |
| `payment_method.paypal.account_id`           | string | PayPal account ID used for payment.                                                                                    |
| `payment_method.paypal.vault`                | object | Outcome of vault creation, if vault with purchase was requested. See [Vault with purchase](#vault-with-purchase).      |
| `payment_method.paypal_guest`                | object | Card payment details for guest checkout, returned only when the cart was completed with `payment_method.paypal_guest`. |
| `billing_address`                            | object | Customer's billing address used for payment.                                                                           |
| `payment_confirmation`                       | object | Order confirmation details from the seller.                                                                            |
| `payment_confirmation.merchant_order_number` | string | Seller's order number for tracking.                                                                                    |
| `payment_confirmation.thank_you_page`        | string | URL to the seller's thank-you page.                                                                                    |
| `payment_confirmation.order_tracking_page`   | string | URL to track the order on the seller's site.                                                                           |
| `validation_issues`                          | array  | Any validation issues encountered during completion.                                                                   |

### Error responses [#error-responses-3]

| HTTP Code | Error                        | Description                                                                                                         |
| --------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `400`     | `INVALID_REQUEST`            | Request format is incorrect                                                                                         |
| `401`     | `AUTHENTICATION_FAILURE`     | Authentication failed due to missing authorization header or invalid credentials                                    |
| `403`     | `NOT_AUTHORIZED`             | Authenticated but not authorized for this operation                                                                 |
| `404`     | `RESOURCE_NOT_FOUND`         | Cart not found                                                                                                      |
| `422`     | `UNPROCESSABLE_ENTITY`       | Payment failed, cart incomplete, or invalid cart state. May include extended error with `business_context`.         |
| `422`     | `MULTIPLE_PAYMENT_METHOD`    | More than one payment source was provided in `payment_method`. Provide either `paypal` or `paypal_guest`, not both. |
| `422`     | `PAYMENT_METHOD_REQUIRED`    | The cart is `CREATED` (not yet `APPROVED`) and no payment source was provided in `payment_method`.                  |
| `422`     | `INVALID_VAULT_ID`           | The `card_vault_id` is invalid, expired, or cannot be resolved.                                                     |
| `422`     | `PAYPAL_XO_APPROVAL_FAILURE` | The card issuer or network declined the guest payment.                                                              |
| `500`     | `INTERNAL_SERVER_ERROR`      | Unexpected server error                                                                                             |

### What's next [#whats-next-3]

The purchase is complete. Store the `merchant_order_number` value for customer service inquiries. Provide the customer with the thank-you page and order tracking URLs.

## Vault with purchase [#vault-with-purchase]

Request a partner-owned vault artifact at the same time as a purchase, so you can charge the customer again later without requiring them to log in to PayPal a second time. The purchase completes for the seller as usual; the vault artifact is created for your platform.

### What you'll do [#what-youll-do-4]

Set `payment_method.paypal.vault` when you call the [Create a cart](#create-a-cart) or [Complete a cart payment](#complete-a-cart-payment) endpoints. PayPal creates the vault artifact only after the cart successfully reaches `COMPLETED`. A failed purchase never creates a vault artifact.

### Request fields [#request-fields]

| Field                            | Type    | Required | Description                                                                                                     |
| -------------------------------- | ------- | -------- | --------------------------------------------------------------------------------------------------------------- |
| `store_in_vault`                 | string  | Yes      | Only `ON_COMPLETION` is supported: creates the vault artifact after the cart reaches `COMPLETED`.               |
| `description`                    | string  | No       | Description shown to the customer during approval and in PayPal's payment token management tools.               |
| `usage_pattern`                  | string  | No       | Expected billing pattern for the vaulted payment source, such as `UNSCHEDULED_POSTPAID` or `RECURRING_PREPAID`. |
| `customer_type`                  | string  | No       | Whether the customer is a `CONSUMER` or a `BUSINESS`. Defaults to `CONSUMER`.                                   |
| `permit_multiple_payment_tokens` | boolean | No       | Allows creating more than one payment token for the same customer and seller combination. Defaults to `false`.  |

### Code sample [#code-sample-3]

```json [expandable]
{
  "items": [
    {
      "item_id": "PAYPAL-ITEM-ID",
      "quantity": "2"
    }
  ],
  "shipping_address": {
    "address_line_1": "500 Hillside Street",
    "admin_area_2": "San Jose",
    "admin_area_1": "CA",
    "postal_code": "95131",
    "country_code": "US"
  },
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
}
```

### Response fields [#response-fields-2]

On completion, the vault outcome is returned under `payment_method.paypal.vault`:

| Field    | Type   | Description                                                                                              |
| -------- | ------ | -------------------------------------------------------------------------------------------------------- |
| `id`     | string | PayPal-generated vault payment token identifier. Use this as the identifier for future token management. |
| `status` | string | `VAULTED` if vault creation succeeded, or `FAILED` if it didn't.                                         |
| `links`  | array  | HATEOAS links for managing the saved payment token.                                                      |

> **Note:** Vault creation failure does not fail the purchase. If the purchase succeeds but vault creation fails, the cart still completes and `payment_method.paypal.vault.status` returns `FAILED`. Check this field before relying on the vault artifact for future charges.

### Response example [#response-example]

```json [expandable]
{
  "id": "5O190127TN364715T",
  "status": "COMPLETED",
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

For the complete field and status reference, see [Vault request](/api/rest/integration/commerce-cart-api/reference#vault-request) and [Vault outcome](/api/rest/integration/commerce-cart-api/reference#vault-outcome) in the API reference.

## Validation issues [#validation-issues]

The `validation_issues` array appears in cart responses when the API detects problems that prevent or may prevent checkout completion. With multi-item carts, some items may succeed while others fail. Each validation issue includes an `item_id` to identify the affected item. Your agent resolves all per-item issues, by removing or replacing the problematic item, before proceeding to checkout. Do not attempt to complete a cart that has unresolved validation issues.

### Validation issue fields [#validation-issue-fields]

| Field                | Type   | Description                                                         |
| -------------------- | ------ | ------------------------------------------------------------------- |
| `code`               | string | Issue code: `INVENTORY_ISSUE`, `SHIPPING_ERROR`, `PAYMENT_ERROR`    |
| `type`               | string | Issue category: `BUSINESS_RULE`, `INVALID_DATA`, `TECHNICAL`        |
| `message`            | string | Technical description of the issue                                  |
| `user_message`       | string | Human-readable message suitable for display to the customer         |
| `item_id`            | string | ID of the affected item, if applicable                              |
| `resolution_options` | array  | Actionable resolution options the agent can present to the customer |

### Resolution options [#resolution-options]

Each `resolution_option` contains an `action` field with one of these values:

| Action                   | Description                                        |
| ------------------------ | -------------------------------------------------- |
| `MODIFY_CART`            | Change item quantities or remove items             |
| `UPDATE_ADDRESS`         | Provide or correct the shipping or billing address |
| `USE_DIFFERENT_PAYMENT`  | Select a different funding source                  |
| `REMOVE_ITEM`            | Remove the specific item causing the issue         |
| `UPDATE_SHIPPING_METHOD` | Select a different shipping option                 |
| `WAIT_FOR_RESTOCK`       | Item is temporarily out of stock; try again later  |
| `CONTACT_SUPPORT`        | Issue requires manual intervention from support    |

### Example: Handling validation issues [#example-handling-validation-issues]

```javascript [expandable]
async function handleValidationIssues(cart) {
  if (!cart.validation_issues || cart.validation_issues.length === 0) {
    return; // No issues
  }

  // Group issues by item_id to handle per-item failures
  const cartLevelIssues = cart.validation_issues.filter(i => !i.item_id);
  const itemIssues = cart.validation_issues.filter(i => i.item_id);

  // Handle cart-level issues (address, payment)
  for (const issue of cartLevelIssues) {
    console.log(`Cart issue: ${issue.user_message}`);
    for (const option of issue.resolution_options) {
      switch (option.action) {
        case 'UPDATE_ADDRESS':
          console.log('Action needed: Update shipping or billing address');
          break;
        case 'USE_DIFFERENT_PAYMENT':
          console.log('Action needed: Select a different payment method');
          break;
        default:
          console.log(`Action needed: ${option.action}`);
      }
    }
  }

  // Handle per-item issues
  for (const issue of itemIssues) {
    console.log(`Item ${issue.item_id}: ${issue.user_message}`);
    for (const option of issue.resolution_options) {
      switch (option.action) {
        case 'REMOVE_ITEM':
          console.log(`Action needed: Remove item ${issue.item_id}`);
          break;
        case 'MODIFY_CART':
          console.log(`Action needed: Update quantity for item ${issue.item_id}`);
          break;
        case 'WAIT_FOR_RESTOCK':
          console.log(`Item ${issue.item_id} is out of stock — try again later`);
          break;
        default:
          console.log(`Action needed: ${option.action} for item ${issue.item_id}`);
      }
    }
  }

  // Do not proceed to checkout until all issues are resolved
  if (cart.validation_issues.length > 0) {
    console.log('Resolve all validation issues before completing checkout.');
  }
}
```

## Error handling [#error-handling]

The Commerce Cart API returns standard HTTP status codes and detailed error messages. Implement proper error handling so customers can recover when something goes wrong.

### Error response format [#error-response-format]

All error responses follow this structure:

```json
{
  "name": "ERROR_NAME",
  "message": "Human-readable error description",
  "debug_id": "7e3a4c5f9b2d1",
  "details": [
    {
      "field": "/items/0/quantity",
      "issue": "MISSING_REQUIRED_PARAMETER"
    }
  ]
}
```

| Field      | Type   | Description                                                                                                                                   |
| ---------- | ------ | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `name`     | string | Error code identifying the type of error                                                                                                      |
| `message`  | string | Human-readable error description                                                                                                              |
| `debug_id` | string | Unique error instance ID. This ID is required by the API and used for PayPal support escalation. Always include this when contacting support. |
| `details`  | array  | Field-specific error details                                                                                                                  |

### Extended 422 error response [#extended-422-error-response]

For HTTP `422` errors, the API may return an extended error structure where each entry in the `details` array includes a `business_context` with validation issues. With multi-item carts, each detail entry identifies the affected item using `item_id`:

```json [expandable]
{
  "name": "UNPROCESSABLE_ENTITY",
  "message": "The requested action could not be performed.",
  "debug_id": "9d4f2c8a1b6e3",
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

For `paypal_guest` completions, a `422` may instead list one entry per missing field required by the guest payment flow:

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

### Common errors and solutions [#common-errors-and-solutions]

The following provides explanations and solutions to help you quickly find and fix issues in your integration.

#### `AUTHENTICATION_FAILURE` (HTTP `401 Unauthorized`) [#authentication_failure-http-401-unauthorized]

Authentication failed due to missing authorization header or invalid credentials.

**Solutions:**

* Verify your access token is valid and not expired
* Check that the `Authorization` header is formatted as `Bearer YOUR-ACCESS-TOKEN`
* Request a new access token if the current one has expired

#### `INVALID_REQUEST` (HTTP `400 Bad Request`) [#invalid_request-http-400-bad-request]

The request format is incorrect or required fields are missing.

**Solutions:**

* Verify all required fields are present
* Check that the `quantity` value is a string, not a number
* Validate JSON syntax before sending
* Verify the request body matches the expected schema

#### `NOT_AUTHORIZED` (HTTP `403 Forbidden`) [#not_authorized-http-403-forbidden]

Authorization failed due to insufficient permissions.

**Solutions:**

* Check that your account has Commerce Cart API scopes enabled
* Contact your PayPal account representative to verify API access
* Verify you have permission for the specific operation

#### `UNPROCESSABLE_ENTITY` (HTTP `422 Unprocessable Entity`) [#unprocessable_entity-http-422-unprocessable-entity]

Business validation failed.

**Common causes and solutions:**

* **Item not found:** Verify the `item_id` exists in the seller's catalog.
* **Invalid shipping address:** Check address format and ensure the location is serviceable.
* **Cart not ready for payment:** Update required fields (shipping address) before completing.
* **Invalid cart state:** Verify the cart is in `CREATED` or `APPROVED` status before attempting payment.
* **Extended 422 with `business_context`:** When `details[]` entries include a `business_context`, parse the `validation_issues` inside it to identify per-item failures and present `resolution_options` to the customer. See [Extended 422 error response](#extended-422-error-response).
* **Multiple or missing payment methods:** Provide exactly one of `payment_method.paypal` or `payment_method.paypal_guest` when completing payment.
* **Guest payment fields missing:** If PayPal returns one or more `*_REQUIRED` issues under `payment_method.paypal_guest`, supply the missing field and retry.

### Retry strategy for transient errors [#retry-strategy-for-transient-errors]

If the server returns an HTTP `500` error, retry the request using exponential backoff to avoid overwhelming the server.

```javascript
async function retryWithBackoff(fn, maxRetries = 3) {
  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    try {
      return await fn();
    } catch (error) {
      if (error.response?.status !== 500 || attempt === maxRetries) {
        throw error;
      }

      const delay = Math.pow(2, attempt) * 1000; // 2s, 4s, 8s
      console.log(`Retry attempt ${attempt} after ${delay}ms`);
      await new Promise(resolve => setTimeout(resolve, delay));
    }
  }
}
```

After an HTTP `500` on `/complete`, the payment might have succeeded even though your client received an error. Retry with the same `PayPal-Request-Id` value as the original request, within 72 hours. The API returns HTTP `200` with the original response instead of processing the payment again. If you didn't send a `PayPal-Request-Id`, get the cart details and check the `status` before you retry. If the status is `COMPLETED`, don't send the request again.

### Idempotent requests [#idempotent-requests]

Use the `PayPal-Request-Id` header to retry requests safely without creating duplicate carts. Replace `YOUR-UNIQUE-REQUEST-ID` with a unique value, such as a UUID. Generate the value once for each cart creation, and reuse the same value on every retry. Use the same approach on `/complete` to retry a payment safely.

The following example shows a create cart request that sends the same `PayPal-Request-Id` on every attempt. It passes the request to the `retryWithBackoff` function from [Retry strategy for transient errors](#retry-strategy-for-transient-errors). If an attempt fails and you retry, the API returns HTTP `200` with the existing cart instead of creating a duplicate.

```javascript
function createCartRequest() {
  return axios.post(url, payload, {
    headers: {
      'Authorization': `Bearer YOUR-ACCESS-TOKEN`,
      'Content-Type': 'application/json',
      'PayPal-Request-Id': 'YOUR-UNIQUE-REQUEST-ID'
    }
  });
}

// If this request fails and you retry with the same PayPal-Request-Id,
// the API returns HTTP 200 with the existing cart instead of creating a duplicate.
// A new cart returns HTTP 201.
const response = await retryWithBackoff(createCartRequest);
```

On `/complete`, the API keeps the key for 72 hours. A retry with the same key returns HTTP `200` with the original response, even if the request body is different. Don't reuse a key for a different request or a different payment.

The API doesn't save `4xx` responses for replay. If a request fails with a `4xx` error, fix the request and send it again with a new key.

## Testing [#testing]

Test your integration thoroughly in the sandbox environment before you go live. The sandbox closely mirrors live behavior but uses test credentials and does not process real payments.

### Sandbox environment [#sandbox-environment]

| Setting        | Value                                                                                     |
| -------------- | ----------------------------------------------------------------------------------------- |
| Base URL       | `https://api-m.sandbox.paypal.com`                                                        |
| OAuth endpoint | `https://api-m.sandbox.paypal.com/v1/oauth2/token`                                        |
| Dashboard      | [PayPal Developer Dashboard](https://developer.paypal.com/dashboard/applications/sandbox) |

### Test scenarios [#test-scenarios]

Verify each of these scenarios before you go live:

**Happy path testing:**

1. Create a cart with a single valid item.
2. Retrieve cart details.
3. Update the item quantity.
4. Update the shipping address and billing address.
5. Select a shipping option.
6. Complete payment successfully.
7. Verify the order confirmation response.
8. Create a cart with multiple valid items and verify all items are present.
9. Update the item list (add a new item, remove an existing item, change a quantity) and verify the response reflects the full replacement.
10. Complete payment on a multi-item cart successfully.
11. Complete payment with `payment_method.paypal_guest` and verify the returned card and customer details.
12. Create a cart with `payment_method.paypal.vault` and verify the vault outcome after completion.

**Status handling testing:**

1. Handle `APPROVED` status to verify that the agent can proceed to `/complete`.
2. Handle `INCOMPLETE` status to verify that the agent can supply missing fields.
3. Handle `PAYER_ACTION_REQUIRED` status to verify that the agent extracts the `payer-action` link and presents it to the customer.
4. Verify that `validation_issues` are parsed and displayed correctly.

**Error handling testing:**

1. Create a cart with an invalid item ID and expect a `422` response.
2. Get details for a non-existent cart and expect a `404` response.
3. Update a cart with an invalid address format and expect a `422` response.
4. Complete payment on an already-completed cart and expect a `422` response.
5. Make requests with an expired token and expect a `401` response.
6. Complete payment with both `paypal` and `paypal_guest` set and expect a `422 MULTIPLE_PAYMENT_METHOD` response.
7. Complete a `paypal_guest` payment with a missing required field and verify the extended `422` lists the specific field.

**Edge case testing:**

1. Test partial item failures: create a cart where some items are valid and others are not, and verify per-item `validation_issues` with `item_id`.
2. Test item replacement through update: send a full item list that adds, removes, and changes quantities in a single request.
3. Verify that checkout is blocked on an `INCOMPLETE` cart with unresolved validation issues.
4. Update a cart multiple times before payment.
5. Send concurrent requests with the same `PayPal-Request-Id` and expect a `200` response on retry.
6. Test request timeout handling.
7. Verify seller multi-item support: test against a seller that does not support multi-item carts.
8. Complete a `payment_method.paypal.vault` request where vault creation fails, and verify the cart still completes with `payment_method.paypal.vault.status = FAILED`.

### Sample test workflow [#sample-test-workflow]

```javascript [expandable]
async function runTestWorkflow(accessToken) {
  console.log('Starting Commerce Cart API test workflow...\n');

  // Step 1: Create cart with multiple items
  console.log('1. Creating cart...');
  const items = [
    { item_id: 'PAYPAL-ITEM-ID-1', quantity: '2' },
    { item_id: 'PAYPAL-ITEM-ID-2', quantity: '1' }
  ];
  const cart = await createCart(accessToken, items);
  console.log(`   Cart created: ${cart.id}`);
  console.log(`   Status: ${cart.status}`);
  console.log(`   Total: ${cart.total_amount.value} ${cart.total_amount.currency_code}\n`);

  // Check for validation issues
  if (cart.validation_issues?.length > 0) {
    console.log('   Validation issues found:');
    cart.validation_issues.forEach(issue => {
      console.log(`   - ${issue.user_message}`);
    });
  }

  // Step 2: Get cart details
  console.log('2. Retrieving cart details...');
  const details = await getCartDetails(accessToken, cart.id);
  console.log(`   Items: ${details.items.length}`);
  console.log(`   Payment options: ${details.payment_method_options.length}\n`);

  // Step 3: Update shipping and billing address
  console.log('3. Updating addresses...');
  const updates = {
    shipping_address: {
      address_line_1: '500 Hillside Street',
      admin_area_2: 'San Jose',
      admin_area_1: 'CA',
      postal_code: '95131',
      country_code: 'US'
    },
    billing_address: {
      address_line_1: '500 Hillside Street',
      admin_area_2: 'San Jose',
      admin_area_1: 'CA',
      postal_code: '95131',
      country_code: 'US'
    }
  };
  const updatedCart = await updateCart(accessToken, cart.id, updates);
  console.log(`   Address updated: ${updatedCart.shipping_address.address_line_1}\n`);

  // Step 4: Check status before completing
  if (updatedCart.status === 'INCOMPLETE') {
    console.log('   Cart is INCOMPLETE - supply missing fields before completing');
    return;
  }

  if (updatedCart.status === 'PAYER_ACTION_REQUIRED') {
    const payerActionLink = updatedCart.links?.find(link => link.rel === 'payer-action');
    console.log('   Customer action required:', payerActionLink?.href);
    return;
  }

  if (updatedCart.validation_issues?.length) {
    console.error('Resolve these validation issues before completing payment:', updatedCart.validation_issues);
    return;
  }

  if (!['CREATED', 'APPROVED'].includes(updatedCart.status)) {
    throw new Error(`Cannot complete cart in status ${updatedCart.status}`);
  }

  // Step 5: Complete payment
  console.log('4. Completing payment...');
  // A CREATED cart needs an explicit payment source.
  // An APPROVED cart already has a payment method, so an empty body is enough.
  const completed = updatedCart.status === 'CREATED'
    ? await completePayment(accessToken, updatedCart.id, {
        payment_method: { paypal: {} }
      })
    : await completePayment(accessToken, updatedCart.id);
  console.log(`   Status: ${completed.status}`);
  console.log(`   Order: ${completed.payment_confirmation.merchant_order_number}\n`);

  console.log('Test workflow completed successfully!');
  return completed;
}
```

## Go live checklist [#go-live-checklist]

Before you process live transactions, verify all items on this checklist.

### Environment [#environment]

* **Credentials updated:** Switch from sandbox to live `client_id` and `client_secret`
* **Base URL updated:** Change from sandbox URL `api-m.sandbox.paypal.com` to live URL `api-m.paypal.com`
* **Scopes verified:** Live account has Commerce Cart API scopes enabled
* **Seller storefront connected:** Live seller account linked and activated

### Cart handling [#cart-handling]

* **Status handling:** All cart statuses handled (`CREATED`, `APPROVED`, `INCOMPLETE`, `PAYER_ACTION_REQUIRED`, `COMPLETED`)
* **Validation issues:** `validation_issues` and `resolution_options` parsed and surfaced to the customer
* **Multi-item carts tested:** Cart creation, item replacement through update, and per-item validation issues handled
* **Incomplete cart checkout blocked:** Agent does not attempt `/complete` on carts with unresolved validation issues
* **Seller multi-item support verified:** Checked the seller's store settings before offering **Add to Cart**

### Error handling and retries [#error-handling-and-retries]

* **Error handling tested:** All error scenarios handled gracefully, including HTTP `401`
* **Retry logic implemented:** Exponential backoff for transient failures
* **Idempotency implemented:** `PayPal-Request-Id` used for cart creation and payment completion
* **Logging configured:** Log cart IDs, request IDs, `debug_id` values, and errors for debugging

### Payments [#payments]

* **Guest payment tested:** `payment_method.paypal_guest` completions handle missing-field errors correctly
* **Vault outcome checked:** Agent checks `payment_method.paypal.vault.status` before relying on a vaulted payment method

### Security [#security]

* **Token management:** Access token refresh logic working correctly
* **Security review:** No credentials in client-side code or logs

### Live configuration [#live-configuration]

```javascript
// Live configuration
const config = {
  baseUrl: 'https://api-m.paypal.com',
  oauthEndpoint: 'https://api-m.paypal.com/v1/oauth2/token',
  clientId: process.env.PAYPAL_CLIENT_ID,  // Load from environment
  clientSecret: process.env.PAYPAL_CLIENT_SECRET  // Never hardcode
};
```

## See also [#see-also]

* **[How the Commerce Cart API supports AI-powered shopping carts](/api/rest/integration/commerce-cart-api):** High-level introduction
* **[Build your first cart and payment with the Commerce Cart API](/api/rest/integration/commerce-cart-api/quick-start):** Create your first cart and complete a test payment
* **[Commerce Cart API reference](/api/rest/integration/commerce-cart-api/reference):** Complete schema documentation with all fields and enumerations
* **[PayPal Authentication](/api/rest/authentication):** OAuth 2.0 setup and credential management

## Legal notices [#legal-notices]

Review the following legal notices that apply when using the Commerce Cart API.

### Fees and pricing [#fees-and-pricing]

Standard PayPal merchant fees apply to Commerce Cart API transactions. For current pricing information, see [PayPal merchant fees](https://www.paypal.com/us/webapps/mpp/merchant-fees).

### Regional availability [#regional-availability]

The Commerce Cart API is available in supported regions only. Contact your PayPal account representative to confirm availability in your target markets.

### Legal agreements [#legal-agreements]

By using the Commerce Cart API, you agree to the [PayPal User Agreement](https://www.paypal.com/us/legalhub/useragreement-full) and [Developer Agreement](https://www.paypal.com/us/legalhub/paypal/xdeveloper-full?locale.x=en_US). Review the [Privacy Statement](https://www.paypal.com/us/legalhub/privacy-full) for data handling practices.
