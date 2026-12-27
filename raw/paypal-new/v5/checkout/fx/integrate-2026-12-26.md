<!-- Source URL: https://developer.paypal.com/v5/checkout/fx/integrate.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Foreign Exchange as a Service
description: Get exchange rate quotes, create orders with a locked rate, capture
  payments, and test your FXaaS integration.
---

# Integrate Foreign Exchange as a Service (/v5/checkout/fx/integrate)



Complete the following steps to integrate FXaaS with your payment method:

1. [Obtain an exchange rate quote](#1-get-exchange-rate-quote): Use the currency exchange API to retrieve and lock an exchange rate for payment processing.
2. [Create order](#2-use-fx_id-and-create-order): Include FXaaS parameters in your payment method's create order calls. This supports local currency payments through the Orders v2 API.
3. [Capture payment](#3-capture-payment): Include FXaaS parameters in the capture order calls.
4. [Handle market moving events](#4-special-case-handle-market-moving-events-force-majeure).
5. [Test the FXaaS setup](#5-test-fxaas-setup).

## Before you integrate [#before-you-integrate]

* [Verify your eligibility](/foreign-exchange-as-a-service#eligibility) to integrate FXaaS.
* Review your [FXaaS contract](/foreign-exchange-as-a-service#eligibility). As part of FXaaS onboarding, PayPal activates FXaaS for your account based on the contract. The contract specifies the rate expiration interval, PayPal's rate refresh time, PayPal FX fees, and other relevant terms. For more information about fees, see the [merchant fees page](https://www.paypal.com/business/paypal-business-fees#statement-13).
* Complete [all mandatory steps to get started](/v5/checkout/fx/get-started). Use the retrieved sandbox app credentials (client ID and Secret) in your code to [generate an access token](/api/rest/#3-get-access-token). The access token is a server-side token that authenticates your app when it accesses PayPal API resources.

## End-to-end workflow [#end-to-end-workflow]

<img src="https://www.paypalobjects.com/ppdevdocs/FXaaS%20Integrate%20-%20Flow.png" alt="Sequence diagram of four phases: quote, create order, capture order, and settlement. Blue steps show the market-moving event retry with a new fx_id." />

## 1. Get exchange rate quote [#1-get-exchange-rate-quote]

Use the [Currency exchange API](/api/pricing/v2) to retrieve and lock an exchange rate.

> **Note:** **Important:** Your FXaaS contract specifies the expiration time, which determines how long the locked exchange rate remains valid after PayPal refreshes its exchange rate. When PayPal processes a payment, it applies the locked exchange rate if the rate's still within the validity period. If the rate is no longer valid, PayPal uses the prevailing exchange rate at the time of processing.

To get an exchange rate quote, choose one of the following:

* Make multiple API calls to [fetch product-specific quotes](#get-a-product-specific-quote).
* Make one API call to [retrieve the exchange rate](#get-exchange-rate-only) between a currency pair, which you can cache and apply to multiple products.

### Get a product-specific quote [#get-a-product-specific-quote]

To retrieve a product-specific quote, call the [Quote exchange rates API](/api/pricing/v2/quote-exchange-rates) (`/v2/pricing/quote-exchange-rates`) in server-side code and include the following parameters in the request payload:

* `base_currency:` Primary holding currency of the account in which PayPal settles money.
* `quote_currency:` Buyer's local currency.
* `base_amount` (optional): Product price in base currency. If you omit this parameter, PayPal returns only the exchange rate and doesn't calculate the `quote_amount`.
* `markup_percent` (optional): Markup percentage added to the base exchange rate to include a conversion fee or account for margin adjustments.

**Response:** When the quote request succeeds, the server-side code receives a `200 OK` response. The response payload includes the following parameters:

* `fx_id:` Unique identifier that associates a quoted FX rate with an order.
* `quote_amount.value:` Product price in the buyer's local currency.
* `exchange_rate:` Conversion rate between the base and quote currencies.
* `expiry_time:` UTC timestamp that specifies the validity period of the quoted FX rate.
* `rate_refresh_time:` Fixed daily UTC timestamp that specifies when PayPal updates its exchange rates.

> **Note:** **Important:**
>
> * The retrieved exchange rates are valid for settlement until `rate_refresh_time`. The `expiry_time` parameter adds a grace period that guarantees the rate even after `rate_refresh_time`.
> * The time between `rate_refresh_time` and `expiry_time`, called the cut-off period, is three hours by default. When you finalize the FXaaS contract, you can request a different cut-off period. PayPal reviews and processes each request case by case.

#### Request

```text lineNumbers
curl -v -X POST 'https://api-m.sandbox.paypal.com/v2/pricing/quote-exchange-rates' \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -d '{
    "quote_items": [
      {
        "base_currency": "USD",
        "quote_currency": "GBP",
        "base_amount": 16.80,
        "markup_percent": 1
      }
    ]
  }'
```

#### Response

```text lineNumbers
HTTP status code: 200
HTTP Headers:
Content-Type": "application/json"
Response payload:
{
  "exchange_rate_quotes": [
    {
      "base_amount": {
        "currency_code": "USD",
        "value": "16.80"
      },
      "quote_amount": {
        "currency_code": "GBP",
        "value": "13.80"
      },
      "exchange_rate": "0.80956391984",
      "fx_id": "MTFFQy05RjkzLTQ4ODkwMjE5LUEzRTAtREQ4OTc1NEQ1NUUw",
      "expiry_time": "2022-03-10T21:30Z",
      "rate_refresh_time": "2022-03-10T18:30Z"
    }
  ]
}
```

### Get exchange rate only [#get-exchange-rate-only]

To retrieve the exchange rate between two currencies, call the [Quote exchange rates API](/api/pricing/v2/quote-exchange-rates) (`/v2/pricing/quote-exchange-rates`) in server-side code and include only the following parameters in the request payload:

* `base_currency:` Primary holding currency of the account in which PayPal settles money.
* `quote_currency:` Buyer's local currency.

**Response:** When the quote request succeeds, the server-side code receives a `200 OK` response. The response payload includes the following parameters:

* `exchange_rate:` Conversion rate between the base and quote currencies.
* `fx_id:` Unique identifier that links a quoted FX rate to an order.
* `expiry_time:` UTC timestamp that defines how long the quoted FX rate remains valid.
* `rate_refresh_time:` Fixed daily UTC timestamp that defines when PayPal refreshes its exchange rates.

> **Note:** **Important:** The retrieved exchange rate is valid for settlement until `rate_refresh_time`. The `expiry_time` parameter adds a grace period that guarantees the rate even after `rate_refresh_time`. The time between `rate_refresh_time` and `expiry_time`, called the cut-off period, is three hours by default. When you finalize the FXaaS contract, you can request a different cut-off period. PayPal reviews and processes each request case by case.

#### Request

```text lineNumbers
curl -v -X POST 'https://api-m.sandbox.paypal.com/v2/pricing/quote-exchange-rates' \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -d '{
    "quote_items": [
      {
        "base_currency": "USD",
        "quote_currency": "GBP"
      }
    ]
  }'
```

#### Response

```text lineNumbers
HTTP status code: 200
HTTP Headers:
Content-Type": "application/json"
Response payload:
{
  "exchange_rate_quotes": [
    {
      "base_amount": {
        "currency_code": "USD",
        "value": "1.00"
      },
      "quote_amount": {
        "currency_code": "GBP",
        "value": "0.744"
      },
      "exchange_rate": "0.7444",
      "expiry_time": "2019-02-28T16:00:00Z",
      "rate_refresh_time": "2019-02-28T14:00:00Z",
      "fx_id": "1qids09fnobhufisfno89h00000"
    }
  ]
}
```

### Save the quote and display prices [#save-the-quote-and-display-prices]

* Save `exchange_rate_quotes[].fx_id` and `exchange_rate_quotes[].quote_amount{}`.
* If you only retrieved the exchange rate, use `exchange_rate_quotes[].quote_amount.value` to calculate product prices in the local currency.
* After authenticating the buyer, show the product prices in the local currency.
* Upon checkout, call the Orders v2 API using the stored `fx_id` as `payment_instruction.payee_receivable_fx_rate_id`.

## 2. Use fx\_id and create order [#2-use-fx_id-and-create-order]

When a buyer completes a purchase, use the [Orders v2 API](/api/orders/v2) to initiate payment processing and create an order in the PayPal system. In server-side code, call the [Create order](/api/orders/v2/orders-create) API (`v2/checkout/orders`) and include the following parameter in the request payload to associate the order with the locked exchange rate:

`payment_instruction.payee_receivable_fx_rate_id:` Set the value to the `fx_id` obtained as part of the exchange rate quote.

> **Note:** **Important:** The locked exchange rate is valid for settlement until `rate_refresh_time`. The `expiry_time` parameter adds a grace period that guarantees the rate even after `rate_refresh_time`. If the Create order request doesn't include the `payment_instruction.payee_receivable_fx_rate_id` parameter, PayPal doesn't consider the additional `expiry_time` during payment capture. PayPal validates whether the `rate_refresh_time` window is valid. If it isn't, PayPal processes the transaction using the prevailing exchange rate at the time of the transaction.

**Response:** When the order creation succeeds, the server-side code receives a `200 OK` response. The response payload includes the following parameters:

* `payee_receivable_fx_rate_id:` Identifier for the quoted FX rate that PayPal associates with the order and applies during capture if the exchange rate is still valid.
* `id:` Unique identifier that PayPal assigns to the created order.
* `links[].href` (with `rel: approve`): URL for payment approval.

#### Request

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
-H "Content-Type: application/json" \
-H "Authorization: Bearer ACCESS-TOKEN" \
-d '{
  "intent": "CAPTURE",
  "purchase_units": [
    {
      "amount": {
        "currency_code": "GBP",
        "value": "13.60"
      },
      "payment_instruction": {
        "payee_receivable_fx_rate_id": "MTFFQy05RjBFLTEyOTlDQTgwLTg3MzMtMzk0ODIwRUEwMTc4"
      }
    }
  ]
}'
```

#### Response

```json lineNumbers
{
  "id": "2E429357R2950060H",
  "intent": "CAPTURE",
  "status": "CREATED",
  "purchase_units": [
    {
      "reference_id": "default",
      "amount": {
        "currency_code": "GBP",
        "value": "13.60"
      },
      "payee": {
        "email_address": "merchant@test.com",
        "merchant_id": "R14RE5TF5HRT5"
      },
      "payment_instruction": {
        "payee_receivable_fx_rate_id": "MTFFQy05RjBFLTEyOTlDQTgwLTg3MzMtMzk0ODIwRUEwMTc4"
      }
    }
  ],
  "create_time": "2022-03-09T06:42:21Z",
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/2E429357R2950060H",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://www.sandbox.paypal.com/checkoutnow?token=2E429357R2950060H",
      "rel": "approve",
      "method": "GET"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/2E429357R2950060H",
      "rel": "update",
      "method": "PATCH"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/2E429357R2950060H/capture",
      "rel": "capture",
      "method": "POST"
    }
  ]
}
```

### Approve the payment [#approve-the-payment]

* Save the `id` returned in the response. This identifier is required to capture the payment after buyer approval.
* Send the buyer to the approval URL to review and approve the payment.
* After the buyer approves the payment, call the Orders v2 > [Capture payment for an order](/api/orders/v2/orders-capture) API.

## 3. Capture payment [#3-capture-payment]

When a buyer approves the payment for the purchase, use the [Orders v2 API](/api/orders/v2) to finalize the payment and move money from the buyer to PayPal. In server-side code, call the [Capture payment for an order](/api/orders/v2/orders-capture) API (`v2/checkout/orders/:id/capture`). Include the `id` from the create order response as a path parameter. PayPal identifies the order and its associated `fx_id` using the path parameter. PayPal determines the locked exchange rate based on the `fx_id`. If the exchange rate is valid, PayPal captures money from the buyer account using the locked exchange rate.

> **Note:** **Important:**
>
> * Capture the completed payment within the FX quote validity window (`expiry_time`) to ensure the locked rate is applied.
> * If the Create order request doesn't include the `payment_instruction.payee_receivable_fx_rate_id` parameter, PayPal doesn't consider the additional `expiry_time` during payment capture. PayPal validates whether the `rate_refresh_time` window is valid. If it isn't, PayPal processes the transaction using the prevailing exchange rate at the time of the transaction.
> * PayPal charges the transaction fee in the buyer's payment currency.

**Response:** When the capture succeeds, the server-side code receives a `200 OK` response. The response payload includes the following parameters:

* `payments.captures[].seller_receivable_breakdown.receivable_amount:` Final amount the merchant receives in their base currency.
* `payments.captures[].seller_receivable_breakdown.exchange_rate:` Exchange rate PayPal applies to convert the quote currency to your base currency.
* `payments.captures[].seller_receivable_breakdown.paypal_fee:` PayPal's transaction fee specified in terms of the quote currency.
* `payments.captures[].id:` Unique identifier for the captured payment.

#### Request

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders/5O190127TN364715T/capture \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ACCESS-TOKEN" \
  -H "PayPal-Request-Id: 7b92603e-77ed-4896-8e78-5dea2050476a"
```

#### Response

```json lineNumbers
{
  "id": "2E429357R2950060H",
  "intent": "CAPTURE",
  "status": "COMPLETED",
  "purchase_units": [
    {
      "reference_id": "default",
      "amount": {
        "currency_code": "GBP",
        "value": "13.60"
      },
      "payee": {
        "email_address": "merchant@test.com",
        "merchant_id": "R14RE5TF5HRT5"
      },
      "payment_instruction": {
        "payee_receivable_fx_rate_id": "MTFFQy05RjBFLTEyOTlDQTgwLTg3MzMtMzk0ODIwRUEwMTc4"
      },
      "soft_descriptor": "PAYPAL *D B S STORE",
      "shipping": {
        "name": {
          "full_name": "John"
        },
        "address": {
          "address_line_1": "2211 N First Street",
          "admin_area_2": "San Jose",
          "postal_code": "95131",
          "country_code": "US"
        }
      },
      "payments": {
        "captures": [
          {
            "id": "3PY98422A48903841",
            "status": "COMPLETED",
            "amount": {
              "currency_code": "GBP",
              "value": "13.60"
            },
            "final_capture": true,
            "seller_protection": {
              "status": "ELIGIBLE",
              "dispute_categories": [
                "ITEM_NOT_RECEIVED",
                "UNAUTHORIZED_TRANSACTION"
              ]
            },
            "seller_receivable_breakdown": {
              "gross_amount": {
                "currency_code": "GBP",
                "value": "13.60"
              },
              "paypal_fee": {
                "currency_code": "GBP",
                "value": "0.66"
              },
              "net_amount": {
                "currency_code": "GBP",
                "value": "12.94"
              },
              "receivable_amount": {
                "currency_code": "USD",
                "value": "16.14"
              },
              "exchange_rate": {
                "source_currency": "GBP",
                "target_currency": "USD",
                "value": "1.247225466845946"
              }
            },
            "links": [
              {
                "href": "https://api-m.sandbox.paypal.com/v2/payments/captures/3PY98422A48903841",
                "rel": "self",
                "method": "GET"
              },
              {
                "href": "https://api-m.sandbox.paypal.com/v2/payments/captures/3PY98422A48903841/refund",
                "rel": "refund",
                "method": "POST"
              },
              {
                "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/2E429357R2950060H",
                "rel": "up",
                "method": "GET"
              }
            ],
            "create_time": "2022-03-09T06:44:55Z",
            "update_time": "2022-03-09T06:44:55Z"
          }
        ]
      }
    }
  ],
  "payer": {
    "name": {
      "given_name": "John",
      "surname": "Doe"
    },
    "email_address": "customer@example.com",
    "payer_id": "QYR5Z8XDVJNXQ",
    "address": {
      "country_code": "US"
    }
  },
  "create_time": "2022-03-09T06:42:21Z",
  "update_time": "2022-03-09T06:44:55Z",
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v2/checkout/orders/2E429357R2950060H",
      "rel": "self",
      "method": "GET"
    }
  ]
}
```

### Save the capture details [#save-the-capture-details]

Save `payments.captures[].id` and `payments.captures[].seller_receivable_breakdown.receivable_amount` for back-end reporting and reconciliation.

## 4. Handle market-moving events (Force majeure) [#4-handle-market-moving-events-force-majeure]

Market-moving events, such as natural disasters or political unrest, can lead to high volatility in currency markets, and PayPal might suspend the FXaaS exchange rate lock guarantee. In response to these events, PayPal updates the exchange rates and issues a new `fx_id` outside the regular refresh cycle.

If such an event occurs after you retrieve an exchange rate quote and before you create an order, the Create an order API call returns a `422 UNPROCESSABLE_ENTITY` response to the server-side code with the following response parameters:

* `issue:` Set to `FX_RATE_CHANGE_DUE_TO_MARKET_EVENT`, which indicates that a market-moving event changed the locked exchange rate.
* `links[].href` with `rel: new_fx_id`: URL to fetch the updated exchange rate quote.

#### Request

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ACCESS-TOKEN" \
  -d '{
    "intent": "CAPTURE",
    "purchase_units": [
      {
        "amount": {
          "currency_code": "GBP",
          "value": "13.60"
        },
        "payment_instruction": {
          "payee_receivable_fx_rate_id": "MTFFQy05RjBFLTEyOTlDQTgwLTg3MzMtMzk0ODIwRUEwMTc4"
        }
      }
    ]
  }'
```

#### Response

```json lineNumbers
{
  "name": "UNPROCESSABLE_ENTITY",
  "message": "The requested action could not be performed, semantically incorrect, or failed business validation.",
  "debug_id": "8872d95df4110",
  "details": [
    {
      "field": "payment_instruction/payee_receivable_fx_rate_id",
      "location": "body",
      "issue": "FX_RATE_CHANGE_DUE_TO_MARKET_EVENT",
      "links": [
        {
          "href": "https://api-m.sandbox.paypal.com/v2/pricing/quote-exchange-rates/MTFFRS1EMDVBLTJDNzFCRUYyLTkzN0MtNDQzQzZDRjY4QjUy",
          "method": "GET",
          "rel": "new_fx_id",
          "encType": "application/json"
        }
      ],
      "description": "The FX rate associated with the specified FX rate ID has been changed due to market events. Please refer to the provided new_fx_id link to retrieve a new FX rate ID and try the request again."
    }
  ],
  "links": [
    {
      "href": "https://developer.paypal.com/api/payments/v2/#error-FX_RATE_CHANGE_DUE_TO_MARKET_EVENT",
      "rel": "information_link",
      "encType": "application/json"
    }
  ]
}
```

### Retry the order with the new quote [#retry-the-order-with-the-new-quote]

* To retrieve the new exchange rate quote, make a `GET` call to the `links[].href` URL (the URL with `links[].rel` set as `new_fx_id`).
* Display the new product prices to buyers.
* Upon checkout, call the Orders v2 API using the new `fx_id` as `payment_instruction.payee_receivable_fx_rate_id`.

> **Note:** **Important:** After the API call that returns the `HTTP 422` response code, any further Create an order API call with the old `fx_id` returns a `200 OK` response with `payee_receivable_fx_rate_id` set to the new `fx_id`. This indicates that PayPal processes payments during capture at the new exchange rate, which is associated with the new `fx_id`.

## 5. Test FXaaS setup [#5-test-fxaas-setup]

Before you go live, test your FXaaS integration in the sandbox. Verify the exchange rate retrieval logic, order creation logic, payment capture logic, and error handling.

After testing, [move your app to production](/api/rest/production/).
