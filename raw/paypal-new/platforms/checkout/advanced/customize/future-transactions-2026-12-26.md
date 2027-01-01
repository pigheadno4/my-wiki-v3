<!-- Source URL: https://developer.paypal.com/platforms/checkout/advanced/customize/future-transactions.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Initiate future transactions
---

# Initiate future transactions (/platforms/checkout/advanced/customize/future-transactions)



## Website Payments Pro merchants can initiate future transactions using a transaction ID [#website-payments-pro-merchants-can-initiate-future-transactions-using-a-transaction-id]

Use your payer's original transaction ID to charge them later with reference transactions. A reference transaction is a transaction you initiate through an established contract with the payer and from which you can derive subsequent payments.

> **Warning:** Important: Reference transactions are only available to Website Payments Pro merchants who have migrated to an Advanced Credit and Debit Card integration.

## Know before you code [#know-before-you-code]

This server-side integration uses [Orders REST API](/api/orders/v2). To complete this integration, you will need:

* An [Advanced Credit and Debit Card Payments integration](/v5/expanded/overview/).
* The original transaction ID for the payer and amount of the transaction.
* A previous order ID.

Reference transactions are also available if you have previously integrated with the `DoReferenceTransaction`API operation ([NVP](/api/nvp-soap/do-reference-transaction-nvp/), [SOAP](/api/nvp-soap/do-reference-transaction-soap/)).

Use Postman to explore and test PayPal APIs.

 

## How it works [#how-it-works]

1. The payer generates a transaction ID when they purchase an item on your site.
2. The payer agrees to a reference transaction.
3. Use the transaction ID in future reference transactions using the same payment method.

## Use cases [#use-cases]

Use reference transactions to:

* Save payers' card details for a future payer-initiated transaction.
* Initiate transactions to charge the payment method based on a previously agreed contract.

## 1. Create an order [#1-create-an-order]

Provide an order ID from a previous transaction or generate a new one.

**API endpoint used:** [Create order](/api/orders/v2)

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Partner-Attribution-Id: BN-CODE' \
  -H 'PayPal-Auth-Assertion: AUTH-ASSERTION-JWT' \
  -d '{
    "intent": "CAPTURE",
    "purchase_units": [
      {
        "amount": {
          "currency_code": "USD",
          "value": "100.00"
        }
      }
    ]
  }'
```

### Modify the code [#modify-the-code]

After you copy the code in the sample request, modify the following:

* `ACCESS-TOKEN`: Your [access token](/api/rest/authentication/).
* `BN-CODE`: Your [PayPal attribution ID](/api/rest/requests/#paypal-partner-attribution-id) to receive revenue attribution. To find your BN code, see [Code and Credential Reference](/platforms/create-account/#bn-code).
* `AUTH-ASSERTION-JWT`: Your [PayPal auth assertion](/api/rest/requests/#paypal-auth-assertion) token.
* `intent`: The value of `intent` in this sample is `CAPTURE`, which captures the payment immediately. You can choose to [separate the authorize and capture](/sdk/js/configuration/#intent) actions by changing the intent to `AUTHORIZE`.

### Step result [#step-result]

A successful request results in the following:

* A return status code of HTTP `201 Created`.
* A JSON response body that contains an order ID, for example, `5O190127TN364715T`.

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "status": "CREATED",
  "links": [
    {
      "href": "https://api-m.paypal.com/v2/checkout/orders/5O190127TN364715T",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://www.paypal.com/checkoutnow?token=5O190127TN364715T",
      "rel": "approve",
      "method": "GET"
    },
    {
      "href": "https://api-m.paypal.com/v2/checkout/orders/5O190127TN364715T",
      "rel": "update",
      "method": "PATCH"
    },
    {
      "href": "https://api-m.paypal.com/v2/checkout/orders/5O190127TN364715T/capture",
      "rel": "capture",
      "method": "POST"
    }
  ]
  }
```

## 2. Authorize payment [#2-authorize-payment]

Authorize payment for an order using a previous transaction ID and order ID. Ensure you have an original transaction ID from a previous transaction made by the same buyer.

**API endpoint used:** [Authorize payment for order](/api/orders/v2)

#### PayPal transaction ID

```text lineNumbers
curl -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T/authorize \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Partner-Attribution-Id: BN-CODE' \
  -H 'PayPal-Auth-Assertion: AUTH-ASSERTION-JWT' \
  -H 'Accept-Language: en_US' \
  -d '{
    "payment_source": {
      "token": {
        "id": "67N9717781765035V",
        "type": "PAYPAL_TRANSACTION_ID"
        }
      }
    }'
```

#### PNREF

```text lineNumbers
curl -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T/authorize \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Partner-Attribution-Id: BN-CODE' \
  -H 'PayPal-Auth-Assertion: AUTH-ASSERTION-JWT' \
  -H 'Accept-Language: en_US' \
  -d '{
    "payment_source": {
      "token": {
        "id": "67N9717781765035V",
        "type": "PNREF"
        }
      }
    }'
```

### Modify the code [#modify-the-code-1]

After you copy the code in the sample request, modify the following:

* `Access-Token`: Your [access token](/api/rest/authentication/).
* `PAYPAL-AUTH-ASSERTION`: Your [PayPal-Auth-Assertion](/api/rest/requests/#paypal-auth-assertion) token.
* `BN-CODE`: Your [PayPal Attribution ID](/api/rest/requests/#paypal-partner-attribution-id) to receive revenue attribution. To find your BN code, see [Code and Credential Reference](/platforms/create-account/#bn-code).
* Order ID: In the URI for the API call, replace the sample ID with your order ID. In the example, the order ID is `5O190127TN364715T`.
* `payment_source`: Replace the `payment_source` sample ID with your transaction ID. In the example, the transaction ID is `67N9717781765035V`.

### Step result [#step-result-1]

A successful request results in the following:

* A return status code of HTTP `201 Created`.
* A JSON response body that contains the order ID and a status of `COMPLETED`.

## 3. Capture payment [#3-capture-payment]

Capture payment for an order using a previous transaction ID and an order ID.

**API endpoint used:** [Capture payment for order](/api/orders/v2)

#### PayPal transaction ID

```text lineNumbers
curl -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T/capture \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Partner-Attribution-Id: BN-CODE' \
  -H 'PayPal-Auth-Assertion: AUTH-ASSERTION-JWT' \
  -H 'PayPal-Request-ID: REQUEST-ID' \
  -H 'Accept-Language: en_US' \
  -d '{
   "payment_source": {
      "token": {
        "id": "67N9717781765035V",
        "type": "PAYPAL_TRANSACTION_ID"
         }
       }
     }'
```

#### PNREF

```text lineNumbers
curl -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T/capture \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Partner-Attribution-Id: BN-CODE' \
  -H 'PayPal-Auth-Assertion: AUTH-ASSERTION-JWT' \
  -H 'PayPal-Request-ID: REQUEST-ID' \
  -H 'Accept-Language: en_US' \
  -d '{
   "payment_source": {
      "token": {
        "id": "67N9717781765035V",
        "type": "PNREF"
         }
       }
     }'
```

### Modify the code [#modify-the-code-2]

After you copy the code in the sample request, modify the following:

* `ACCESS-TOKEN`: Your [access token](/api/rest/authentication/).
* `BN-CODE`: Your [PayPal Attribution ID](/api/rest/requests/#paypal-partner-attribution-id) to receive revenue attribution. To find your BN code, see [Code and Credential Reference](/platforms/create-account/#bn-code).
* `AUTH-ASSERTION-JWT`: Your [PayPal auth assertion](/api/rest/requests/#paypal-auth-assertion) token.
* Order ID: In the URI for the API call, replace the sample ID with your order ID. In the example, the order ID is `5O190127TN364715T`.
* `REQUEST-ID`: Replace the sample ID with a unique ID you generate. This ID helps prevent duplicate authorizations if the API call gets disrupted. For more information, see [API idempotency](/reference/guidelines/idempotency/).
* `payment_source`: Replace the `payment_source` sample ID with your transaction ID. In the example, the transaction ID is `67N9717781765035V`.

### Step result [#step-result-2]

A successful request results in the following:

* A return status code of HTTP `201 Created`.
* A JSON response body that contains the order ID and a status of `COMPLETED`.
