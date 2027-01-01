<!-- Source URL: https://developer.paypal.com/v5/checkout/auth-capture.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Authorize a payment and capture funds later
description: Use PayPal's authorize and capture model to hold funds, verify
  stock, and finalize payments later.
badges:
  - type: neutral
    text: JavaScript SDK v5
  - type: neutral
    text: STANDARD
  - type: neutral
    text: DIRECT MERCHANT
---

# Authorize a payment and capture funds later (/v5/checkout/auth-capture)



The PayPal Checkout integration supports a 2-step authorize and capture payment model.

Authorize a buyer's funds before you capture them, then settle the purchase later. An authorization places a hold on the funds and is valid for 29 days. For example, use authorize and capture to complete a task before finalizing the payment, such as verifying that you have the item in stock.

## How it works [#how-it-works]

1. The payer checks out and provides a payment method.
2. You authorize the payment.
3. A hold is placed on the payment method until you are ready to capture payment.
4. You finalize the transaction and capture the payment.
5. The payer's payment method is charged.

## Know before you code [#know-before-you-code]

> **Info:**
>
> ### You need a developer account to get sandbox credentials [#you-need-a-developer-account-to-get-sandbox-credentials]
>
> PayPal uses the following REST API credentials, which you can get from the developer dashboard:
>
> * **Client ID**: Authenticates your account with PayPal and identifies an app in your sandbox.
> * **Client secret**: Authorizes an app in your sandbox. Keep this secret safe and don't share it.
>
> [Dashboard](/dashboard/)
>
> [Read the guide](/sandbox-testing/overview)

> **Info:**
>
> ### PayPal Checkout [#paypal-checkout]
>
> This feature modifies an existing PayPal Checkout integration and uses the following:
>
> * [JavaScript SDK:](/sdk/js/reference) Adds PayPal-supported payment methods.
> * [Orders REST API:](/api/orders/v2) Create, update, retrieve, authorize, and capture orders.
> * [Payments REST API:](/api/payments/v2) Authorize, capture, retrieve, and refund payments.
>
> [PayPal Checkout](/checkout)

> **Info:**
>
> ### Explore PayPal APIs with Postman [#explore-paypal-apis-with-postman]
>
> You can use Postman to explore and test PayPal APIs. Learn more in our [Postman guide](/api/rest/postman).

## 1. Separate authorize and capture in the approval intent [#1-separate-authorize-and-capture-in-the-approval-intent]

The default approval intent of the JavaScript SDK is to both authorize the transaction and capture payment immediately. To split authorize and capture into separate actions, add `&intent=authorize` to the JavaScript SDK script tag, as shown in the following example:

```text lineNumbers
<script
  src="https://www.paypal.com/sdk/js?client-id=CLIENT_ID&intent=authorize">
</script>
```

## 2. Authorize payment [#2-authorize-payment]

The `onApprove` function in the default integration captures the payment immediately. Replace the existing `onApprove` function with the following code. This code authorizes the payment but doesn't capture it.

```text lineNumbers
onApprove: function(data) {
  // Authorize the transaction
  return fetch('/my-server/authorize-paypal-order', {
    method: 'post',
    body: JSON.stringify({
      orderID: data.orderID
    })
  })
  .then(response => response.json())
  .then((authorizePayload) => {
      // Get the authorization id from your payload
      const authorizationID = authorizePayload.authorizationID;
      // Optional message given to purchaser
      alert(`
        You have authorized this transaction.
        Order ID: ${data.orderID}
        Authorization ID: ${authorizationID}
      `);

      // Later you can use your server to validate and capture the transaction
    });
  })
}
```

### Step result [#step-result]

A successful authorization results in:

* A `Pending` transaction in your business account.
* A hold on the money that is valid for 29 days. After a successful authorization, capture the payment within the 3-day honor period. Payment capture is subject to risk and money availability.

You can use your server-side code to capture the order ID and authorization ID passed in the `fetch` method in the `onApprove` function.

## 3. Capture order and authorization IDs [#3-capture-order-and-authorization-ids]

Each server implementation is different. Make sure you have logic in your server-side code to receive the order ID and authorization ID that you pass from the client-side JavaScript `fetch` function.

## 4. Save order information [#4-save-order-information]

Copy the following code and modify it to save the details to your server-side database:

### Sample request [#sample-request]

API endpoint used: [Show order details](/api/orders/v2/orders-get)

```text lineNumbers
curl -v -X GET https://api-m.sandbox.paypal.com/v2/checkout/orders/48S239579N169645 \\
  -H "Content-Type: application/json" \\
  -H "Authorization: Bearer ACCESS-TOKEN" \\
```

**Modify the code**

After you copy the code in the sample request, modify the following:

* `Access-Token` - Your access token.
* Order ID - In the URI for the API call, replace the sample ID with your order ID. In this example, the sample order ID is `48S239579N169645`.

### Step result [#step-result-1]

A successful request results in the following:

* A return status code of HTTP `200 OK`.
* A JSON response body containing order details that you can save to your server-side database.

After you capture the order details, you can complete any business tasks, such as verifying you have the item in stock, before you capture the payment.

### Sample response [#sample-response]

```json lineNumbers
{
  "id": "48S239579N1696452",
  "intent": "AUTHORIZE",
  "purchase_units": [{
    "reference_id": "default",
    "amount": {
      "currency_code": "USD",
      "value": "30.00"
    },
    "payee": {
      "email_address": "payee@example.com",
      "merchant_id": "JK9AB28SRU4XL"
    },
    "shipping": {
      "name": {
        "full_name": "Firstname Lastname"
      },
      "address": {
        "address_line_1": "123 Main St.",
        "admin_area_2": "Anytown",
        "admin_area_1": "CA",
        "postal_code": "12345",
        "country_code": "US"
      }
    },
    "payments": {
      "authorizations": [{
        "status": "CREATED",
        "id": "66P728836U784324A",
        "amount": {
          "currency_code": "USD",
          "value": "30.00"
        },
        "seller_protection": {
          "status": "ELIGIBLE",
          "dispute_categories": ["ITEM_NOT_RECEIVED", "UNAUTHORIZED_TRANSACTION"]
        },
        "expiration_time": "2020-01-01T15:57:51Z",
        "links": [{
          "href": "https://api-m.sandbox.paypal.com/v2/payments/authorizations/66P728836U784324A",
          "rel": "self",
          "method": "GET"
        }, {
          "href": "https://api-m.sandbox.paypal.com/v2/payments/authorizations/66P728836U784324A/capture",
          "rel": "capture",
          "method": "POST"
        }, {
          "href": "https://api-m.sandbox.paypal.com/v2/payments/authorizations/66P728836U784324A/void",
          "rel": "void",
          "method": "POST"
        }, {
          "href": "https://api-m.sandbox.paypal.com/v2/payments/authorizations/66P728836U784324A/reauthorize",
          "rel": "reauthorize",
          "method": "POST"
        }, {
          "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/48S239579N1696452",
          "rel": "up",
          "method": "GET"
        }],
        "create_time": "2020-02-03T15:57:51Z",
        "update_time": "2020-02-03T15:57:51Z"
      }]
    }
  }],
  "payer": {
    "name": {
      "given_name": "Firstname",
      "surname": "Lastname"
    },
    "email_address": "payer@example.com",
    "payer_id": "8Y7QBG68GYPHQ",
    "address": {
      "country_code": "US"
    }
  },
  "create_time": "2020-02-03T15:57:17Z",
  "update_time": "2020-02-03T15:57:51Z",
  "links": [{
    "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/48S239579N1696452",
    "rel": "self",
    "method": "GET"
  }],
  "status": "COMPLETED"
}
```

## 5. Reauthorize payment [#5-reauthorize-payment]

If you haven't captured the payment within 3 days of authorization, you can reauthorize the payment to make sure the money is still available.

You can issue multiple reauthorizations within the 29-day authorization period after the honor period expires. A reauthorization generates a new authorization ID and restarts the 3-day honor period. Use the new authorization ID on subsequent captures.

If you reauthorize on the 27th day of the authorization period, you get only 2 days of the honor period.

To reauthorize a payment, copy the following code and modify it.

### Sample request [#sample-request-1]

API endpoint used: [Reauthorize authorized payment](/api/payments/v2/authorizations-reauthorize)

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/payments/authorizations/66P728836U784324A/reauthorize \\
  -H "Content-Type: application/json" \\
  -H "Authorization: Bearer ACCESS-TOKEN" \\
  -H "PayPal-Request-Id: PAYPAL-REQUEST-ID" \\
```

**Modify the code**

After you copy the code in the sample request, modify the following:

* `Access-Token` - Your [access token](/api/rest/authentication/).
* Authorization ID - In the URI of the API call, replace the sample ID with your authorization ID. In this example, the authorization ID is `66P728836U784324A`.
* `PAYPAL-REQUEST-ID` - Replace the sample ID with a unique alphanumeric ID that you generate. The PayPal request ID helps prevent duplicate authorizations if the API call is interrupted. For more information, see [API idempotency](/api/rest/reference/idempotency).

### Step result [#step-result-2]

A successful request results in the following:

* A return status code of HTTP `201 Created`.
* A JSON response body containing a new authorization ID that you can use to capture the payment.

### Sample response [#sample-response-1]

```json lineNumbers
{
  "id": "8AA831015G517922L",
  "status": "CREATED",
  "links": [{
    "rel": "self",
    "method": "GET",
    "href": "https://api-m.paypal.com/v2/payments/authorizations/8AA831015G517922L"
  }, {
    "rel": "capture",
    "method": "POST",
    "href": "https://api-m.paypal.com/v2/payments/authorizations/8AA831015G517922L/capture"
  }, {
    "rel": "void",
    "method": "POST",
    "href": "https://api-m.paypal.com/v2/payments/authorizations/8AA831015G517922L/void"
  }, {
    "rel": "reauthorize",
    "method": "POST",
    "href": "https://api-m.paypal.com/v2/payments/authorizations/8AA831015G517922L/reauthorize"
  }]
}
```

## 6. Capture payment [#6-capture-payment]

To capture the payment, copy the following code and modify it.

### Sample request [#sample-request-2]

API endpoint used: [Capture authorized payment](/api/payments/v2/authorizations-capture)

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/payments/authorizations/66P728836U784324A/capture \\
  -H "Content-Type: application/json" \\
  -H "Authorization: Bearer ACCESS-TOKEN" \\
  -H "PayPal-Request-Id: PAYPAL-REQUEST-ID" \\
```

**Modify the code**

After you copy the code in the sample request, modify the following:

* `ACCESS-TOKEN` - Your [access token](/api/rest/authentication/).
* Authorization ID - In the URI for the API call, replace the sample ID with your authorization ID. The authorization ID is either the original authorization ID or the ID from reauthorizing the transaction. In this example, the authorization ID is `66P728836U784324A`.
* `PAYPAL-REQUEST-ID` - Replace the sample ID with a unique alphanumeric ID you generate. The PayPal request ID helps prevent duplicate authorizations if the API call is interrupted. For more information, see [API idempotency](/api/rest/reference/idempotency).

### Step result [#step-result-3]

A successful request results in the following:

* A return status code of HTTP `201 Created`.
* A JSON response body containing details for the captured payment. Use the that is ID returned if you need to [refund the transaction](/api/payments/v2/captures-refund) in the future.
* The transaction in your business account changes from `Pending` to `Completed`.

### Sample response [#sample-response-2]

```json lineNumbers
{
  "id": "5KA38057EC136584R",
  "status": "COMPLETED",
  "links": [{
    "href": "https://api-m.sandbox.paypal.com/v2/payments/captures/5KA38057EC136584R",
    "rel": "self",
    "method": "GET"
  }, {
    "href": "https://api-m.sandbox.paypal.com/v2/payments/captures/5KA38057EC136584R/refund",
    "rel": "refund",
    "method": "POST"
  }, {
    "href": "https://api-m.sandbox.paypal.com/v2/payments/authorizations/66P728836U784324A",
    "rel": "up",
    "method": "GET"
  }]
}
```

## Next steps and customizations [#next-steps-and-customizations]

> **Info:** Test integration
>
> Test in the sandbox environment before going live.

> **Info:** Go live
>
> Move from PayPal's production environment to go live.

> **Info:** Implement 3D Secure
>
> Authenticate cardholders through card issuers.

> **Info:** Authorization and honor period
>
> Authorization and capture timing for 2-step payments.

> **Info:** Payments API
>
> Learn more about the Payments API.

> **Info:** Void an authorization
>
> Cancel an authorized payment using the Payments API.

> **Info:** Handle a refund
>
> Refund a captured payment using the Payments API.
