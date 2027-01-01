<!-- Source URL: https://developer.paypal.com/api/rest/integration/commerce-cart-api/quick-start.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Build your first cart and payment with the Commerce Cart API
description: Get an access token, create a cart and complete a test payment with
  the Commerce Cart API in the sandbox.
---

# Build your first cart and payment with the Commerce Cart API (/api/rest/integration/commerce-cart-api/quick-start)



Use this quick start guide to set up the Commerce Cart API and complete your first test payment. You'll create a cart, add items, and process a payment in your sandbox.

## What you'll accomplish [#what-youll-accomplish]

By the end of this guide, you will:

* Obtain an access token to authenticate with the API.
* Create a shopping cart with items from a seller's storefront.
* Complete a test payment in the sandbox environment.
* Know where to go next for advanced integration flows.

## Prerequisites [#prerequisites]

You need the following to complete this guide:

* A PayPal partner account with Commerce Cart API access
* Your OAuth 2.0 client ID and secret from the [PayPal Developer Dashboard](https://developer.paypal.com/dashboard/applications/sandbox)
* A connected seller storefront in sandbox (your PayPal account representative can help set this up)
* cURL or any HTTP client to call the API

## Get your credentials [#get-your-credentials]

Get your sandbox API credentials from the [PayPal Developer Dashboard](https://developer.paypal.com/dashboard/applications/sandbox). Use your client ID and secret to obtain an access token. For detailed setup instructions, see [Get started with PayPal REST APIs](/api/get-started).

## 1. Get an access token [#1-get-an-access-token]

Before you call the API, exchange your client credentials for an access token.

### Code sample [#code-sample]

```bash
curl -X POST https://api-m.sandbox.paypal.com/v1/oauth2/token \
  -u 'YOUR-CLIENT-ID:YOUR-CLIENT-SECRET' \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  -d 'grant_type=client_credentials'
```

### Sample response [#sample-response]

```json
{
  "access_token": "A21AAJ...",
  "token_type": "Bearer",
  "expires_in": 32400
}
```

Save the `access_token` value. Include it in the `Authorization` header for all subsequent requests.

**What you'll see:** A JSON response with an `access_token` string that starts with `A21AAJ`. The token is valid for the number of seconds shown in `expires_in`.

## 2. Create a cart [#2-create-a-cart]

Create a cart with items from the seller's catalog. You need the PayPal item IDs for the products you want to add.

### Code sample [#code-sample-1]

```bash
curl -X POST https://api-m.sandbox.paypal.com/v1/commerce/carts \
  -H 'Authorization: Bearer YOUR-ACCESS-TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{
    "items": [
      {
        "item_id": "PAYPAL-ITEM-ID",
        "quantity": "2"
      }
    ]
  }'
```

* **Optional fields:** You can also include `shipping_address` and `billing_address` objects in the request body when you create the cart. These fields are not required at creation time, but passing them early can streamline the checkout flow. See the [Create a cart](/api/rest/integration/commerce-cart-api/reference#create-a-cart) endpoint details for the full list of supported fields.

* **Idempotent requests:** Include a `PayPal-Request-Id` header with a unique value for each new cart you create. If you send the same `PayPal-Request-Id` again, the API returns an HTTP `200` response with the existing cart instead of creating a duplicate. A new cart returns HTTP `201`.

### Sample response (HTTP `201`) [#sample-response-http-201]

```json [expandable]
{
  "id": "5O190127TN364715T",
  "status": "CREATED",
  "merchant_domain": "storefront.com",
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
      "unit_amount": {
        "value": "10.00",
        "currency_code": "USD"
      }
    }
  ],
  "payment_method_options": [
    {
      "type": "PAYPAL",
      "description": "PayPal Account"
    }
  ]
}
```

Save the `id` value. This is your cart ID for the next steps.

**What you'll see:** The response includes the cart `id`, a `status` of `CREATED`, the calculated `total_amount`, and the available `payment_method_options`.

## 3. Complete the payment [#3-complete-the-payment]

Finalize the purchase by calling the complete endpoint with your cart ID.

> **Note:** If the cart requires customer approval, the cart status changes to `APPROVED` before you can call `/complete`. In that case, verify the status is `APPROVED` before proceeding. For the full approval flow, see the [Integration guide](/api/rest/integration/commerce-cart-api/integrate).

### Code sample [#code-sample-2]

```bash
curl -X POST https://api-m.sandbox.paypal.com/v1/commerce/carts/5O190127TN364715T/complete \
  -H 'Authorization: Bearer YOUR-ACCESS-TOKEN' \
  -H 'Content-Type: application/json' \
  -d '{
    "payment_method": {
      "paypal": {}
    }
  }'
```

### Sample response [#sample-response-1]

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
  "total_amount": {
    "value": "22.00",
    "currency_code": "USD"
  },
  "payment_confirmation": {
    "merchant_order_number": "ORDER_NUMBER-123456",
    "thank_you_page": "https://storefront.com/thank-you/ORDER_NUMBER-123456",
    "order_tracking_page": "https://storefront.com/track/ORDER_NUMBER-123456"
  }
}
```

**What you'll see:** The `status` changes to `COMPLETED` and the response includes a `payment_confirmation` object with the seller order number and tracking links.

## Verify your integration [#verify-your-integration]

Confirm the integration worked by checking the response from Step 3:

1. The `status` field shows `COMPLETED`.
2. The `payment_confirmation` object contains a `merchant_order_number`.
3. The response includes links to the seller's thank-you and order tracking pages.

You can also send a `GET` request to `/v1/commerce/carts/{CART-ID}` at any time to check the current cart status.

### Handle non-completed cart statuses [#handle-non-completed-cart-statuses]

The cart status might not be `COMPLETED` immediately. Your integration should handle these statuses:

| Status                  | Description                                                                            | What to do                                                                                                                                                                                                                         |
| ----------------------- | -------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `CREATED`               | Cart created and ready for updates or payment.                                         | Call the [Update a cart](/api/rest/integration/commerce-cart-api/reference#update-a-cart) endpoint to add items or change addresses, or call the [Complete the payment](#3-complete-the-payment) endpoint to finalize the payment. |
| `APPROVED`              | The customer approved the cart and a payment method. The cart is ready for completion. | Call the [Complete the payment](#3-complete-the-payment) endpoint to finalize the payment.                                                                                                                                         |
| `PAYER_ACTION_REQUIRED` | Customer action is required before checkout can continue.                              | Redirect the customer to the `payer-action` URL in the response links array. Wait for the customer to complete authentication and approval before proceeding.                                                                      |
| `INCOMPLETE`            | Cart created but is missing required information or has unresolved validation issues.  | Resolve any issues, supply the missing fields, and retry.                                                                                                                                                                          |
| `COMPLETED`             | Payment processed and order finalized.                                                 | No further action needed. You cannot perform further operations. Read `payment_confirmation` for order details.                                                                                                                    |

## Common errors and solutions [#common-errors-and-solutions]

When you integrate with the Commerce Cart API, you might encounter these HTTP errors. For a full list, see an overview of [Common errors](/api/rest/integration/commerce-cart-api/reference#error-codes).

### `INVALID_REQUEST` (HTTP `400 Bad Request`) [#invalid_request-http-400-bad-request]

The request body is missing required fields or contains invalid values.

**Common causes**:

* A required field such as `items` is missing.
* An `item_id` is missing or has the wrong format.
* A field value has the wrong format or type.

**How to fix:** Check the error response `details` array for the specific field and issue. See [Common errors](/api/rest/integration/commerce-cart-api/reference#error-codes) for `INVALID_REQUEST` error details.

### `AUTHENTICATION_FAILURE` (HTTP `401 Unauthorized`) [#authentication_failure-http-401-unauthorized]

Your access token is missing, expired, or malformed. This is an authentication failure, meaning the API cannot verify your identity.

**Common causes**:

* The `Authorization` header is missing from the request.
* The access token has expired. Tokens are valid for a limited time (see `expires_in` in the token response).
* The token value is malformed or truncated.

**How to fix:** Request a new access token using Step 1 and retry your request.

### `NOT_AUTHORIZED` (HTTP `403 Forbidden`) [#not_authorized-http-403-forbidden]

Your credentials are valid, but your account does not have permission to access this resource. This is an authorization failure, meaning your identity is confirmed but you lack the required access.

**Common causes**:

* Your partner account does not have Commerce Cart API access enabled.
* You are calling an endpoint that requires additional permissions.

**How to fix:** Contact your PayPal account representative to verify your account has Commerce Cart API access. See [Common errors](/api/rest/integration/commerce-cart-api/reference#error-codes) for `NOT_AUTHORIZED` error details.

### `UNPROCESSABLE_ENTITY` (HTTP `422 Unprocessable Entity`) [#unprocessable_entity-http-422-unprocessable-entity]

The request is well-formed, but the server could not process it due to business logic errors such as inventory issues.

**Common causes**:

* An `item_id` does not match a valid product in the seller's catalog.
* One or more items are out of stock or have insufficient inventory.
* A business rule prevents the cart from being created or updated.

**How to fix:** Check the error response `details` array for the specific issue and resolution options. See [Common errors](/api/rest/integration/commerce-cart-api/reference#error-codes) for `UNPROCESSABLE_ENTITY` error details.

## Next steps [#next-steps]

* **[Integrate the Commerce Cart API to build AI-powered shopping carts](/api/rest/integration/commerce-cart-api/integrate):** Complete implementation guide with cURL examples

## See also [#see-also]

* **[How the Commerce Cart API supports AI-powered shopping carts](/api/rest/integration/commerce-cart-api):** High-level introduction
* **[Commerce Cart API reference](/api/rest/integration/commerce-cart-api/reference):** Complete schema documentation with all fields and enumerations
* **[Troubleshooting](/api/rest/integration/commerce-cart-api/reference#error-codes):** Resolve common errors such as `INVALID_REQUEST`, `NOT_AUTHORIZED`, `UNPROCESSABLE_ENTITY` and authentication failures

## Legal notices [#legal-notices]

Review the following legal notices that apply when using the Commerce Cart API.

### Fees and pricing [#fees-and-pricing]

Standard PayPal merchant fees apply to Commerce Cart API transactions. For current pricing information, see [PayPal merchant fees](https://www.paypal.com/us/webapps/mpp/merchant-fees).

### Regional availability [#regional-availability]

The Commerce Cart API is available in supported regions only. Contact your PayPal account representative to confirm availability in your target markets.

### Legal agreements [#legal-agreements]

By using the Commerce Cart API, you agree to the [PayPal User Agreement](https://www.paypal.com/us/legalhub/useragreement-full) and [Developer Agreement](https://www.paypal.com/us/legalhub/paypal/xdeveloper-full?locale.x=en_US). Review the [Privacy Statement](https://www.paypal.com/us/legalhub/privacy-full) for data handling practices.
