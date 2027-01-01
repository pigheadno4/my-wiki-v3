<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/zip/accept-zip-payments/create-order.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Create order
badges:
  - type: neutral
    text: LIMITED
---

# Create order (/limited-release/alternative-payment-methods/zip/accept-zip-payments/create-order)



Create an order to begin the Zip payment process.

Automatic capture occurs immediately after buyer approval, streamlining the payment process by eliminating the need for manual intervention to complete the transaction.

## Automatic flow [#automatic-flow]

Include payment source details directly in the create order request for a streamlined integration.

Use a [valid access token](/api/rest/#3-get-access-token) and send a `POST` request to `/v2/checkout/orders` with [request body parameters](#request-and-response-parameters) including `intent` set to `CAPTURE`, `purchase_units` with amount and currency (USD or AUD only), `invoice_id` (mandatory for Zip), `payment_source` with Zip details, and `processing_instruction` set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.

#### Sample request

```text lineNumbers
curl -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "PayPal-Request-Id: <UNIQUE_REQUEST_ID>" \
  -d '{
  "intent": "CAPTURE",
  "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
  "payment_source": {
    "zip": {
      "name": {
        "given_name": "Jim",
        "surname": "Carrey"
      },
      "country_code": "US",
      "phone": {
        "country_code": "1",
        "national_number": "4085551234"
      },
      "billing_address": {
        "address_line_1": "2211 N 1st St.",
        "admin_area_1": "CA",
        "admin_area_2": "San Jose",
        "postal_code": "95131",
        "country_code": "US"
      },
      "experience_context": {
        "return_url": "https://www.example.com/returnUrl",
        "cancel_url": "https://www.example.com/cancelUrl"
      }
    }
  },
  "purchase_units": [
    {
      "reference_id": "default",
      "amount": {
        "breakdown": {
            "item_total": {
                "currency_code": "USD",
                "value": "34.10"
            },
            "tax_total": {
                "currency_code": "USD",
                "value": "2.00"
            }
        },
        "currency_code": "USD",
        "value": "36.10"
      },
      "payee": {
        "merchant_id": "M683SLY6MTM78",
        "email_address": "destaccount1@hotmail.com"
      },
      "custom_id": "Custom-1234",
      "invoice_id": "Invoice-1760356117",
      "shipping": {
        "name": {
          "full_name": "John Doe"
        },
        "address": {
          "address_line_1": "2211 N 1st St.",
          "admin_area_1": "CA",
          "admin_area_2": "San Jose",
          "postal_code": "95131",
          "country_code": "US"
        }
      },
      "items": [
        {
          "name": "Shirt",
          "quantity": "1",
          "supplementary_data": [],
          "postback_data": [],
          "unit_amount": {
            "currency_code": "USD",
            "value": "12.05"
          },
          "tax": {
            "currency_code": "USD",
            "value": "1.00"
          }
        },
        {
          "name": "Trouser",
          "quantity": "1",
          "supplementary_data": [],
          "postback_data": [],
          "unit_amount": {
            "currency_code": "USD",
            "value": "22.05"
          },
          "tax": {
            "currency_code": "USD",
            "value": "1.00"
          }
        }
      ]
    }
  ]
}'
```

#### Sample response

```json lineNumbers
{
    "id": "9N023599LJ9976946",
    "intent": "CAPTURE",
    "status": "PAYER_ACTION_REQUIRED",
    "payment_source": {
        "zip": {
            "name": {
                "given_name": "Jim",
                "surname": "Carrey"
            },
            "phone": {
                "country_code": "1",
                "national_number": "4085551234"
            },
            "billing_address": {
                "address_line_1": "2211 N 1st St.",
                "admin_area_2": "San Jose",
                "admin_area_1": "CA",
                "postal_code": "95131",
                "country_code": "US"
            },
            "country_code": "US"
        }
    },
    "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
    "purchase_units": [
        {
            "reference_id": "default",
            "amount": {
                "currency_code": "USD",
                "value": "36.10",
                "breakdown": {
                    "item_total": {
                        "currency_code": "USD",
                        "value": "34.10"
                    },
                    "tax_total": {
                        "currency_code": "USD",
                        "value": "2.00"
                    }
                }
            },
            "payee": {
                "email_address": "destaccount1@hotmail.com",
                "merchant_id": "M683SLY6MTM78"
            },
            "custom_id": "Custom-1234",
            "invoice_id": "Invoice-1760356117",
            "items": [
                {
                    "name": "Shirt",
                    "unit_amount": {
                        "currency_code": "USD",
                        "value": "12.05"
                    },
                    "tax": {
                        "currency_code": "USD",
                        "value": "1.00"
                    },
                    "quantity": "1"
                },
                {
                    "name": "Trouser",
                    "unit_amount": {
                        "currency_code": "USD",
                        "value": "22.05"
                    },
                    "tax": {
                        "currency_code": "USD",
                        "value": "1.00"
                    },
                    "quantity": "1"
                }
            ],
            "shipping": {
                "name": {
                    "full_name": "John Doe"
                },
                "address": {
                    "address_line_1": "2211 N 1st St.",
                    "admin_area_2": "San Jose",
                    "admin_area_1": "CA",
                    "postal_code": "95131",
                    "country_code": "US"
                }
            }
        }
    ],
    "links": [
        {
            "href": "https://te-managed-zip.qa.paypal.com:18824/v2/checkout/orders/9N023599LJ9976946",
            "rel": "self",
            "method": "GET"
        },
        {
            "href": "https://te-managed-zip.qa.paypal.com/payment/zip?token=9N023599LJ9976946",
            "rel": "payer-action",
            "method": "GET"
        }
    ]
}
```

The response includes the `payer-action` link to redirect the buyer to Zip.

On successful order creation, complete the Zip payment with these steps:

1. **Review order response:** PayPal returns order ID with `PAYER_ACTION_REQUIRED` status and `payer-action` link
2. [Redirect your buyer](/limited-release/alternative-payment-methods/zip/accept-zip-payments/redirect-buyer/): Send the buyer to the `payer-action` URL to complete payment on Zip's platform
3. [Monitor payment status](/limited-release/alternative-payment-methods/zip/accept-zip-payments/track-payment-status/): Buyer approves payment and order status automatically changes to `COMPLETED`
4. **Payment captured:** The payment is automatically captured upon buyer approval (no additional capture call needed for Zip)
5. [Notify the buyer](/limited-release/alternative-payment-methods/zip/accept-zip-payments/notify-buyer/): Display order confirmation and send receipt or tracking information to complete the purchase experience.

## Request and response parameters [#request-and-response-parameters]

Select a tab to view either the required request parameters or the expected response parameters for partner referrals.

#### Request body parameters

### Request parameters [#request-parameters]

| Parameter name                                                            | Description                                                                                                      |
| ------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `intent`<br />Required, string                                            | Indicates whether payment is captured immediately or authorized for later capture.                               |
| `processing_instruction`<br />Required, string                            | Specifies how the order is processed. Must be set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` for automatic capture. |
| `payment_source`<br />Required, object                                    | Payment method for the order. Must contain a `zip` object.                                                       |
| `payment_source.zip`<br />Required, object                                | Details of the Zip payment method.                                                                               |
| `payment_source.zip.name`<br />Required, object                           | Name of the buyer.                                                                                               |
| `payment_source.zip.name.given_name`<br />Required, string                | First name of the buyer.                                                                                         |
| `payment_source.zip.name.surname`<br />Required, string                   | Last name of the buyer.                                                                                          |
| `payment_source.zip.country_code`<br />Required, string                   | Country where Zip payment will be processed. Valid values: `US` (United States) or `AU` (Australia).             |
| `payment_source.zip.phone`<br />Required, object                          | Phone number of the buyer.                                                                                       |
| `payment_source.zip.phone.country_code`<br />Required, string             | Country calling code. Valid values: `1` for US, `61` for AU.                                                     |
| `payment_source.zip.phone.national_number`<br />Required, string          | National phone number without country code.                                                                      |
| `payment_source.zip.billing_address`<br />object                          | Optional billing address for enhanced fraud screening. When provided, all sub-fields are required.               |
| `payment_source.zip.billing_address.address_line_1`<br />Required, string | Street address of the buyer.                                                                                     |
| `payment_source.zip.billing_address.admin_area_1`<br />Required, string   | State or province code. Valid values: US states (For example, CA, TX) or Australian states.                      |
| `payment_source.zip.billing_address.admin_area_2`<br />Required, string   | City name of the billing address.                                                                                |
| `payment_source.zip.billing_address.postal_code`<br />Required, string    | Postal or ZIP code of the billing address.                                                                       |
| `payment_source.zip.billing_address.country_code`<br />Required, string   | Country code for billing address. Valid values: `US` or `AU`.                                                    |
| `payment_source.zip.experience_context`<br />Required, object             | Configuration for the buyer's checkout experience.                                                               |
| `payment_source.zip.experience_context.return_url`<br />Required, string  | URL to redirect the buyer after payment approval.                                                                |
| `payment_source.zip.experience_context.cancel_url`<br />Required, string  | URL to redirect the buyer for cancelled or failed payment.                                                       |
| `purchase_units`<br />Required, array                                     | Array containing purchase details for the order.                                                                 |
| `purchase_units[].reference_id`<br />string                               | Reference ID for the purchase unit. Defaults to `default`.                                                       |
| `purchase_units[].amount`<br />Required, object                           | Total amount and currency for the purchase.                                                                      |
| `purchase_units[].amount.currency_code`<br />Required, string             | Three-character currency code for Zip payments. Valid values: `USD` (US Dollar) or `AUD` (Australian Dollar).    |
| `purchase_units[].amount.value`<br />Required, string                     | Total amount value.                                                                                              |
| `purchase_units[].amount.breakdown`<br />object                           | Breakdown of the total amount by category.                                                                       |
| `purchase_units[].invoice_id`<br />Required, string                       | Merchant's invoice number.                                                                                       |
| `purchase_units[].custom_id`<br />string                                  | Custom identifier for merchant tracking.                                                                         |
| `purchase_units[].payee`<br />object                                      | Recipient of the payment.                                                                                        |
| `purchase_units[].shipping`<br />Recommended, object                      | Shipping information for the order.                                                                              |
| `purchase_units[].items`<br />Recommended, array                          | Array of line item details for the purchase.                                                                     |

#### Response parameters

### Response parameters [#response-parameters]

| Parameter name                     | Description                                                                                                                                                                                                             |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                               | Unique order identifier for tracking and future API calls.                                                                                                                                                              |
| `intent`                           | Payment intent. Returns `CAPTURE` for Zip orders.                                                                                                                                                                       |
| `status`                           | Order status indicating the current state:                 `PAYER_ACTION_REQUIRED` - Zip configured, waiting for buyer to approve payment on Zip's page`COMPLETED` - Payment captured successfully after buyer approval |
| `processing_instruction`           | Confirms automatic capture setting. (`ORDER_COMPLETE_ON_PAYMENT_APPROVAL`).                                                                                                                                             |
| `payment_source`                   | Zip payment details included in the order response.                                                                                                                                                                     |
| `purchase_units`                   | Array of purchase unit details including amounts, items, and shipping.                                                                                                                                                  |
| `purchase_units[].soft_descriptor` | Statement descriptor that appears on buyer's statement.                                                                                                                                                                 |
| `create_time`                      | Timestamp when the order was created.                                                                                                                                                                                   |
| `links`                            | HATEOAS links array. Contains `payer-action` link for redirecting buyer to Zip.                                                                                                                                         |

> **Note:** **Note:**
>
> * When you send a `GET` request to `/v2/customer/partner-referrals/{partner_referral_id}`, the response only includes the user data you provided for the merchant. It does not include any information the merchant may have entered directly on PayPal.com.
> * This section documents only a subset of relevant request and response parameters. For the exhaustive list of request parameters, see [API reference](/api/partner-referrals/v2#partner-referrals_create).
