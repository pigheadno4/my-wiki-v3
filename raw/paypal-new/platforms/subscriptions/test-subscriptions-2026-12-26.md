<!-- Source URL: https://developer.paypal.com/platforms/subscriptions/test-subscriptions.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Test and go live with subscriptions
---

# Test and go live with subscriptions (/platforms/subscriptions/test-subscriptions)



You can run negative tests on your integration to manage the responses you give to your customers.

## Know before you code [#know-before-you-code]

> **Info:**
>
> ### You'll need OAuth 2.0 tokens to authenticate requests [#youll-need-oauth-20-tokens-to-authenticate-requests]
>
> Before you trigger a simulation, you'll need to you need to get an access token.
>
> [Get access token](/api/rest/authentication/)

> **Info:**
>
> ### Explore PayPal APIs with Postman [#explore-paypal-apis-with-postman]
>
> Use Postman to explore and test PayPal APIs. Learn more in our [Postman guide](/api/rest/postman/)

## Test flow [#test-flow]

Test a transaction to see the subscription created in the merchant account.

### Test the transaction as a buyer [#test-the-transaction-as-a-buyer]

1. Select the PayPal button on the page.
2. Use the sandbox personal login information from the Developer Dashboard to log in and simulate the buyer making a purchase.
3. In the Checkout window, notice the purchase amount in the upper right corner. USD is the default currency. You can customize the JavaScript SDK with different currency codes.

> **Warning:** **Availability:** The JavaScript SDK `onShippingChange`, `onShippingAddressChange`, and `onShippingOptionsChange` functions are not compatible with Subscriptions.

4. Select the pull-down arrow next to the purchase amount. The subscription details are available for the buyer to review. It should appear similar to the following image:

<img src="https://www.paypalobjects.com/ppdevdocs/img/docs/ppcp-b/configure-payments/subscriptions/subscription_details.png" alt="Subscription,details,in,checkout" />

5. Complete the flow.

### Confirm funds move from the buyer account [#confirm-funds-move-from-the-buyer-account]

1. Use the sandbox personal account you used to complete the purchase to log in to [https://www.sandbox.paypal.com/myaccount/autopay/connect/](https://www.sandbox.paypal.com/myaccount/autopay/connect/). This URL takes you to the automatic payments page in the sandbox personal account.
2. Confirm the subscription appears in the active automatic payment list. Select the active automatic payment to see the details of the subscription.
3. Log out of the account.

### Confirm funds move to the merchant account [#confirm-funds-move-to-the-merchant-account]

1. Use the sandbox business account information from the Developer Dashboard to log in to [https://www.sandbox.paypal.com/billing/subscriptions](https://www.sandbox.paypal.com/billing/subscriptions). This URL takes you to the subscriptions management page in the sandbox business account.
2. Confirm the subscription made by the test buyer appears on the **Subscriptions** tab. Select the subscription to see the details of the subscription.
3. Log out of the account.

## Simulation methods [#simulation-methods]

To trigger a simulation for the Subscriptions API, you can use either a [JSON pointer in the request payload](/platforms/subscriptions/test-subscriptions/#use-a-json-pointer-in-the-request-payload) or a [path parameter in the request URI](/platforms/subscriptions/test-subscriptions/#use-a-path-parameter-in-the-request-uri).

### Use a JSON pointer in the request payload [#use-a-json-pointer-in-the-request-payload]

| Trigger   | Test value  | Simulated error response |
| --------- | ----------- | ------------------------ |
| `plan_id` | `ERRSUB033` | `NOT_AUTHORIZED`         |

#### Request [#request]

```text lineNumbers
curl -X POST \
  https://api-m.sandbox.paypal.com/v1/billing/subscriptions \
  -H 'Authorization: Bearer  <Access Token>'
  -d '{
        "plan_id": "ERRSUB033",
            "start_time": "2020-02-06T15:00:00Z",
            "quantity": "1",
            "shipping_amount": {
                "currency_code": "USD",
                "value": "12.00"
            },
            "subscriber": {
                "name": {
                    "given_name": "John",
                    "surname": "Doe"
                },
                "email_address": "customer@example.com",
                "shipping_address": {
                    "name": {
                        "full_name": "John Doe"
                    },
                    "address": {
                        "address_line_1": "2211 N First Street",
                        "address_line_2": "Building 17",
                        "admin_area_2": "San Jose",
                        "admin_area_1": "CA",
                        "postal_code": "95131",
                        "country_code": "US"
                    }
                }
            },
            "application_context": {
                "brand_name": "Walmart Inc",
                "locale": "en-US",
                "shipping_preference": "SET_PROVIDED_ADDRESS",
                "user_action": "SUBSCRIBE_NOW",
                "payment_method": {
                    "payer_selected": "PAYPAL_CREDIT",
                    "payee_preferred": "IMMEDIATE_PAYMENT_REQUIRED"
                },
                "return_url": "http://zoho.com/returnUrl",
                "cancel_url": "http://zoho.com/cancelUrl"
            }
        }'
```

#### Response [#response]

```json lineNumbers
{
  "name": "NOT_AUTHORIZED",
  "debugId": "b1d1f06c7246c",
  "message": "Authorization failed due to insufficient permissions.",
  "details": [
      {
          "issue": "PERMISSION_DENIED",
          "description": "You do not have permission to access or perform operations on this resource."
      }
  ],
  "links": [
      {
          "href": "https://developer.paypal.com/docs/api/v1/billing/subscriptions#PERMISSION_DENIED",
          "rel": "information_link",
          "method": "GET"
      }
  ]
}
```

### Use a path parameter in the request URI [#use-a-path-parameter-in-the-request-uri]

| Trigger or test value                         | Simulated error response |
| --------------------------------------------- | ------------------------ |
| `v1/billing/subscriptions/ERRSUB068/activate` | `RESOURCE_NOT_FOUND`     |

#### Request [#request-1]

```text lineNumbers
curl -X GET \
  https://api-m.sandbox.paypal.com/v1/billing/subscriptions/ERRSUB068/activate \
  -H 'Authorization: Bearer <Access Token>' \
  -H 'Content-Type: application/json' \
  -d '{
     "reason": "Reactivating the subscription"
  }
}'
```

#### Response [#response-1]

```json lineNumbers
{
    "name": "RESOURCE_NOT_FOUND",
    "message": "The specified resource does not exist.",
    "debug_id": "c2d1f06c7246c",
     "details": [
        {
            "issue": "INVALID_RESOURCE_ID",
            "description": "Requested resource ID was not found",
            "value": "I-TT452GLLEP1G"
        }
    ],
    "links": [
        {
            "href": "https://developer.paypal.com/api/rest/",
            "rel": "information_link"
        }
    ]
}
```

## Test values [#test-values]

Use the following test values to trigger positive and negative responses for these subscriptions actions:

[**Product**](/platforms/subscriptions/test-subscriptions/#product)

* [Create product](/platforms/subscriptions/test-subscriptions/#create-product)
* [Get product](/platforms/subscriptions/test-subscriptions/#get-product)
* [List products](/platforms/subscriptions/test-subscriptions/#list-products)
* [Update product](/platforms/subscriptions/test-subscriptions/#update-product)

[**Plan**](/platforms/subscriptions/test-subscriptions/#plan)

* [Create plan](/platforms/subscriptions/test-subscriptions/#create-plan)
* [Activate plan](/platforms/subscriptions/test-subscriptions/#activate-plan)
* [Deactivate plan](/platforms/subscriptions/test-subscriptions/#deactivate-plan)
* [Get plan](/platforms/subscriptions/test-subscriptions/#get-plan)
* [List plans](/platforms/subscriptions/test-subscriptions/#list-plans)
* [Update plan](/platforms/subscriptions/test-subscriptions/#update-plan)
* [Change plan pricing](/platforms/subscriptions/test-subscriptions/#change-plan-pricing)

[**Subscription**](/platforms/subscriptions/test-subscriptions/#subscription)

* [Create subscription](/platforms/subscriptions/test-subscriptions/#create-subscription)
* [Activate subscriptions](/platforms/subscriptions/test-subscriptions/#activate-subscriptions)
* [Get subscription](/platforms/subscriptions/test-subscriptions/#get-subscription)
* [Update subscription](/platforms/subscriptions/test-subscriptions/#update-subscription)
* [Revise subscription](/platforms/subscriptions/test-subscriptions/#revise-subscription)
* [Suspend subscription](/platforms/subscriptions/test-subscriptions/#suspend-subscription)
* [Capture subscription](/platforms/subscriptions/test-subscriptions/#capture-subscription)
* [Get subscription transaction](/platforms/subscriptions/test-subscriptions/#get-subscription-transaction)
* [Cancel subscription](/platforms/subscriptions/test-subscriptions/#cancel-subscription)

### Product [#product]

> **Info:** **Note:** Test values are case sensitive.

#### Create product [#create-product]

**Negative response test values**

Use the JSON pointer in the request payload to simulate the following error responses at `POST /v1/catalogs/products`.

| Trigger | Test value  | Simulated error response |
| ------- | ----------- | ------------------------ |
| `name`  | `ERRCAT001` | `INTERNAL_SERVER_ERROR`  |
| `name`  | `ERRCAT002` | `NOT_AUTHORIZED`         |
| `name`  | `ERRCAT003` | `INVALID_REQUEST`        |
| `name`  | `ERRCAT004` | `INVALID_REQUEST`        |
| `name`  | `ERRCAT005` | `UNPROCESSABLE_ENTITY`   |

#### Get product [#get-product]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `GET /v1/catalogs/products/{test_value}`.

| Trigger or test value             | Simulated error response |
| --------------------------------- | ------------------------ |
| `/v1/catalogs/products/ERRCAT008` | `INTERNAL_SERVER_ERROR`  |
| `/v1/catalogs/products/ERRCAT009` | `NOT_AUTHORIZED`         |
| `/v1/catalogs/products/ERRCAT010` | `RESOURCE_NOT_FOUND`     |

#### List products [#list-products]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `GET /v1/billing/plans/?&total_required={test_value}`.

| Trigger or test value                            | Simulated error response |
| ------------------------------------------------ | ------------------------ |
| `/v1/catalogs/products?total_required=ERRCAT006` | `INTERNAL_SERVER_ERROR`  |
| `/v1/catalogs/products?total_required=ERRCAT007` | `NOT_AUTHORIZED`         |

#### Update product [#update-product]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `PATCH /v1/catalog/products/{test_value}`.

| Trigger or test value             | Simulated error response |
| --------------------------------- | ------------------------ |
| `/v1/catalogs/products/ERRCAT011` | `INTERNAL_SERVER_ERROR`  |
| `/v1/catalogs/products/ERRCAT012` | `NOT_AUTHORIZED`         |
| `/v1/catalogs/products/ERRCAT013` | `INVALID_REQUEST`        |
| `/v1/catalogs/products/ERRCAT014` | `UNPROCESSABLE_ENTITY`   |

### Plan [#plan]

> **Info:** **Note:** Test values are case sensitive.

#### Create plan [#create-plan]

**Negative response test values**

Use the JSON pointer in the request payload to simulate the following error responses at `POST /v1/billing/plans/`.

| Trigger | Test value  | Simulated error response |
| ------- | ----------- | ------------------------ |
| `name`  | `ERRSUB001` | `INTERNAL_SERVER_ERROR`  |
| `name`  | `ERRSUB002` | `NOT_AUTHORIZED`         |
| `name`  | `ERRSUB003` | `INVALID_REQUEST`        |
| `name`  | `ERRSUB004` | `UNPROCESSABLE_ENTITY`   |

#### Activate plan [#activate-plan]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `POST/v1/billing/plans/{test_value}/activate`.

| Trigger or test value                  | Simulated error response |
| -------------------------------------- | ------------------------ |
| `/v1/billing/plans/ERRSUB015/activate` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/plans/ERRSUB016/activate` | `NOT_AUTHORIZED`         |
| `/v1/billing/plans/ERRSUB017/activate` | `RESOURCE_NOT_FOUND`     |
| `/v1/billing/plans/ERRSUB018/activate` | `UNPROCESSABLE_ENTITY`   |

#### Deactivate plan [#deactivate-plan]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `POST /v1/billing/plans/{test_value}/deactivate`.

| Trigger or test value                    | Simulated error response |
| ---------------------------------------- | ------------------------ |
| `/v1/billing/plans/ERRSUB019/deactivate` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/plans/ERRSUB020/deactivate` | `NOT_AUTHORIZED`         |
| `/v1/billing/plans/ERRSUB021/deactivate` | `RESOURCE_NOT_FOUND`     |
| `/v1/billing/plans/ERRSUB022/deactivate` | `UNPROCESSABLE_ENTITY`   |

#### Get plan [#get-plan]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `GET /v1/billing/plans/{test_value}`.

| Trigger or test value         | Simulated error response |
| ----------------------------- | ------------------------ |
| `/v1/billing/plans/ERRSUB008` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/plans/ERRSUB009` | `NOT_AUTHORIZED`         |
| `/v1/billing/plans/ERRSUB009` | `RESOURCE_NOT_FOUND`     |

#### List plans [#list-plans]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `GET /v1/billing/plans/?page_size=3&page=1&total_required={test_value}`.

| Trigger or test value                                           | Simulated error response |
| --------------------------------------------------------------- | ------------------------ |
| `/v1/billing/plans?page_size=3&page=1&total_required=ERRSUB005` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/plans?page_size=3&page=1&total_required=ERRSUB006` | `NOT_AUTHORIZED`         |
| `/v1/billing/plans?page_size=3&page=1&total_required=ERRSUB007` | `INVALID_REQUEST`        |

#### Update plan [#update-plan]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `PATCH /v1/billing/plans/{test_value}`.

| Trigger or test value         | Simulated error response |
| ----------------------------- | ------------------------ |
| `/v1/billing/plans/ERRSUB011` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/plans/ERRSUB012` | `NOT_AUTHORIZED`         |
| `/v1/billing/plans/ERRSUB013` | `RESOURCE_NOT_FOUND`     |
| `/v1/billing/plans/ERRSUB014` | `INVALID_REQUEST`        |

#### Change plan pricing [#change-plan-pricing]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `POST /v1/billing/plans/{test_value}/update-pricing-schemes`.

| Trigger or test value                                | Simulated error response |
| ---------------------------------------------------- | ------------------------ |
| `/v1/billing/plans/ERRSUB023/update-pricing-schemes` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/plans/ERRSUB024/update-pricing-schemes` | `NOT_AUTHORIZED`         |
| `/v1/billing/plans/ERRSUB025/update-pricing-schemes` | `INVALID_REQUEST`        |
| `/v1/billing/plans/ERRSUB026/update-pricing-schemes` | `RESOURCE_NOT_FOUND`     |
| `/v1/billing/plans/ERRSUB027/update-pricing-schemes` | `UNPROCESSABLE_ENTITY`   |
| `/v1/billing/plans/ERRSUB028/update-pricing-schemes` | `UNPROCESSABLE_ENTITY`   |
| `/v1/billing/plans/ERRSUB029/update-pricing-schemes` | `UNPROCESSABLE_ENTITY`   |
| `/v1/billing/plans/ERRSUB030/update-pricing-schemes` | `UNPROCESSABLE_ENTITY`   |
| `/v1/billing/plans/ERRSUB031/update-pricing-schemes` | `UNPROCESSABLE_ENTITY`   |

### Subscription [#subscription]

> **Info:** **Note:** Test values are case sensitive.

#### Create subscription [#create-subscription]

**Negative response test values**

Use the JSON pointer in the request payload to simulate the following error responses at `POST /v1/billing/subscriptions`.

| Trigger   | Test value  | Simulated error response |
| --------- | ----------- | ------------------------ |
| `plan_id` | `ERRSUB032` | `INTERNAL_SERVER_ERROR`  |
| `plan_id` | `ERRSUB033` | `NOT_AUTHORIZED`         |
| `plan_id` | `ERRSUB034` | `INVALID_REQUEST`        |
| `plan_id` | `ERRSUB035` | `INVALID_REQUEST`        |
| `plan_id` | `ERRSUB036` | `INVALID_REQUEST`        |
| `plan_id` | `ERRSUB037` | `INVALID_REQUEST`        |
| `plan_id` | `ERRSUB038` | `INVALID_REQUEST`        |
| `plan_id` | `ERRSUB039` | `UNPROCESSABLE_ENTITY`   |
| `plan_id` | `ERRSUB040` | `UNPROCESSABLE_ENTITY`   |

#### Activate subscriptions [#activate-subscriptions]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `POST /v1/billing/subscriptions/{test_value}/activate`.

| Trigger or test value                          | Simulated error response |
| ---------------------------------------------- | ------------------------ |
| `/v1/billing/subscriptions/ERRSUB066/activate` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/subscriptions/ERRSUB067/activate` | `NOT_AUTHORIZED`         |
| `/v1/billing/subscriptions/ERRSUB068/activate` | `RESOURCE_NOT_FOUND`     |
| `/v1/billing/subscriptions/ERRSUB069/activate` | `UNPROCESSABLE_ENTITY`   |
| `/v1/billing/subscriptions/ERRSUB070/activate` | `UNPROCESSABLE_ENTITY`   |

#### Get subscription [#get-subscription]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `GET /v1/billing/subscriptions/{test_value}`.

| Trigger or test value                 | Simulated error response |
| ------------------------------------- | ------------------------ |
| `/v1/billing/subscriptions/ERRSUB044` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/subscriptions/ERRSUB045` | `NOT_AUTHORIZED`         |
| `/v1/billing/subscriptions/ERRSUB046` | `RESOURCE_NOT_FOUND`     |

#### Update subscription [#update-subscription]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `PATCH /v1/billing/subscriptions/{test_value}`.

| Trigger or test value                 | Simulated error response |
| ------------------------------------- | ------------------------ |
| `/v1/billing/subscriptions/ERRSUB047` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/subscriptions/ERRSUB048` | `NOT_AUTHORIZED`         |
| `/v1/billing/subscriptions/ERRSUB049` | `RESOURCE_NOT_FOUND`     |
| `/v1/billing/subscriptions/ERRSUB050` | `INVALID_REQUEST`        |
| `/v1/billing/subscriptions/ERRSUB051` | `UNPROCESSABLE_ENTITY`   |
| `/v1/billing/subscriptions/ERRSUB052` | `UNPROCESSABLE_ENTITY`   |

#### Revise subscription [#revise-subscription]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `POST /v1/billing/subscriptions/{test_value}/revise`.

| Trigger or test value                        | Simulated error response |
| -------------------------------------------- | ------------------------ |
| `/v1/billing/subscriptions/ERRSUB053/revise` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/subscriptions/ERRSUB054/revise` | `NOT_AUTHORIZED`         |
| `/v1/billing/subscriptions/ERRSUB055/revise` | `INVALID_REQUEST`        |
| `/v1/billing/subscriptions/ERRSUB056/revise` | `UNPROCESSABLE_ENTITY`   |

#### Suspend subscription [#suspend-subscription]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `POST /v1/billing/subscriptions/{test_value}/suspend`.

| Trigger or test value                         | Simulated error response |
| --------------------------------------------- | ------------------------ |
| `/v1/billing/subscriptions/ERRSUB059/suspend` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/subscriptions/ERRSUB060/suspend` | `NOT_AUTHORIZED`         |
| `/v1/billing/subscriptions/ERRSUB061/suspend` | `INVALID_REQUEST`        |
| `/v1/billing/subscriptions/ERRSUB062/suspend` | `UNPROCESSABLE_ENTITY`   |

#### Capture subscription [#capture-subscription]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `POST /v1/billing/subscriptions/{test_value}/capture`.

| Trigger or test value                         | Simulated error response |
| --------------------------------------------- | ------------------------ |
| `/v1/billing/subscriptions/ERRSUB071/capture` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/subscriptions/ERRSUB072/capture` | `NOT_AUTHORIZED`         |
| `/v1/billing/subscriptions/ERRSUB073/capture` | `RESOURCE_NOT_FOUND`     |
| `/v1/billing/subscriptions/ERRSUB074/capture` | `INVALID_REQUEST`        |
| `/v1/billing/subscriptions/ERRSUB075/capture` | `INVALID_REQUEST`        |

#### Get subscription transaction [#get-subscription-transaction]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `GET /v1/billing/subscriptions/{test_value}/transactions`.

| Trigger or test value                              | Simulated error response |
| -------------------------------------------------- | ------------------------ |
| `/v1/billing/subscriptions/ERRSUB076/transactions` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/subscriptions/ERRSUB076/transactions` | `NOT_AUTHORIZED`         |
| `/v1/billing/subscriptions/ERRSUB076/transactions` | `RESOURCE_NOT_FOUND`     |
| `/v1/billing/subscriptions/ERRSUB076/transactions` | `INVALID_REQUEST`        |

#### Cancel subscription [#cancel-subscription]

**Negative response test values**

Use the path parameter in the request URI method to simulate the following error responses at `POST /v1/billing/subscriptions/{test_value}/cancel`.

| Trigger or test value                        | Simulated error response |
| -------------------------------------------- | ------------------------ |
| `/v1/billing/subscriptions/ERRSUB063/cancel` | `INTERNAL_SERVER_ERROR`  |
| `/v1/billing/subscriptions/ERRSUB064/cancel` | `NOT_AUTHORIZED`         |
| `/v1/billing/subscriptions/ERRSUB065/cancel` | `RESOURCE_NOT_FOUND`     |

## Error handling [#error-handling]

An error includes:

* The error name and description.
* A link to error-related documentation.
* A debug ID.
* Error details.

### API errors [#api-errors]

| HTTP status code | Error name               | Message                                                                                             | Details                                                                                                                                    |
| ---------------- | ------------------------ | --------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `400`            | `INVALID_REQUEST`        | Request is not well-formed, syntactically incorrect, or violates schema.                            | A required field is missing.                                                                                                               |
| `401`            | `AUTHENTICATION_FAILURE` | Authorization error occurred.                                                                       | Authorization error occurred. Check your credentials.                                                                                      |
| `403`            | `NOT_AUTHORIZED`         | Authorization failed due to insufficient permissions.                                               | You do not have permission to access or perform operations on this resource.                                                               |
| `404`            | `RESOURCE_NOT_FOUND`     | The specified resource does not exist.                                                              | Requested resource ID was not found.                                                                                                       |
| `422`            | `UNPROCESSABLE_ENTITY`   | The requested action could not be performed, semantically incorrect, or failed business validation. | Invalid plan status for activate action; plan status should be either inactive or created.                                                 |
| `500`            | `INTERNAL_SERVER_ERROR`  | An internal server error has occurred.                                                              | Resend the request at another time. If this error continues, contact [PayPal Merchant Technical Support](https://www.paypal-support.com/). |

### Sample error response [#sample-error-response]

```json lineNumbers
{
  "name": "INVALID_REQUEST",
  "message": "Request is not well-formed, syntactically incorrect, or violates schema",
  "debug_id": "6u3y6fca61718",
  "details": [{
    "field": "/plan_id",
    "issue": "MISSING_REQUIRED_PARAMETER",
    "description": "A required field is missing.",
    "location": "body"
  }],
  "links": [{
    "href": "https://developer.paypal.com/docs/api/v2/payments/#INVALID_REQUEST",
    "rel": "information_link",
    "method": "GET"
  }]
}
```

## Go live [#go-live]

1. Change the base URL for all your REST API calls from `https://api-m.sandbox.paypal.com` to `https://api-m.paypal.com`.
2. Change the references to your sandbox API credentials to the live credentials. To get live API credentials, [create a live REST API](/platforms/get-started/#get-api-credentials).
