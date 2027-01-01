<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/create-order-auto-authorization.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Create order for automatic authorization
badges:
  - type: neutral
    text: LIMITED
---

# Create order for automatic authorization (/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/create-order-auto-authorization)



Automatic authorization occurs immediately after buyer approval, streamlining the payment process. Create orders for automatic authorization using two available flows.

* [Single-step flow](#single-step-flow): Include payment source details directly in the create order request for a streamlined integration
* [Multi-step flow](#multi-step-flow): Create the order first, then add payment source details in a separate step for more flexibility

## Single-step flow [#single-step-flow]

Use a [valid access token](/api/rest/#3-get-access-token) and send a POST request `/v2/checkout/orders` with request body parameters including `intent`, `purchase_units` with amount and currency, `payment_source` with Klarna details, and `processing_instruction` set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.

On successful order creation, complete the Klarna payment with these steps:

1. **Review order response**: PayPal returns order ID with `PAYER_ACTION_REQUIRED` status and `payer-action` link
2. **Redirect your buyer**: Send the buyer to the `payer-action` URL to complete payment on Klarna's platform
3. **Monitor payment status**: Buyer approves payment and order status automatically changes to `COMPLETED`
4. [Capture the payment](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/capture-payment/): Send POST request to `/v2/payments/authorizations/{authorization_id}/capture` with the authorization ID from the order details
5. [Notify the buyer](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/notify-buyer/): Send order confirmation to the buyer

#### Sample request

```text lineNumbers
curl -X POST https://api.sandbox.paypal.com/v2/checkout/orders \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer <ACCESS-TOKEN>' \
  -d '{
    "intent": "AUTHORIZE",
    "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
    "payment_source": {
        "klarna": {
            "authorization_context": {
                "authorization_expiry": "2025-10-18T23:37:39Z"
            },
            "country_code": "GB",
            "billing_address": {
                "address_line_1":  "10 New Burlington Street",
                "admin_area_2": "London",
                "admin_area_1": "Greater London",
                "postal_code": "W1S 3BE",
                "country_code": "GB"
            },
            "name": {
                "given_name": "John",
                "surname": "Doe"
            },
            "email_address": "customer@email.uk",
            "phone": {
                "national_number": "7755564318",
                "country_code": "44"
            },
            "experience_context": {
                "locale": "en-GB",
                "acquiring_channel": "ECOMMERCE",
                "return_url": "https://www.example.com/returnUrl",
                "cancel_url": "https://www.example.com/cancelUrl"
            }
        }
    },
    "purchase_units": [
        {
            "payee": {
                "merchant_id": "YR8FPJ7TDVD6A"
            },
            "amount": {
                "currency_code": "GBP",
                "value": 30,
                "breakdown": {
                    "item_total": {
                        "currency_code": "GBP",
                        "value": 30
                    },
                    "shipping": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "handling": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "tax_total": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "shipping_discount": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    }
                }
            },
            "items": [
                {
                    "name": "jersey",
                    "description": "jersey",
                    "sku": "",
                    "unit_amount": {
                        "currency_code": "GBP",
                        "value": "15.00"
                    },
                    "tax": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "category": "PHYSICAL_GOODS",
                    "quantity": "1"
                },
                {
                    "name": "jersey",
                    "description": "jersey",
                    "sku": "",
                    "unit_amount": {
                        "currency_code": "GBP",
                        "value": "15.00"
                    },
                    "tax": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "category": "PHYSICAL_GOODS",
                    "quantity": "1"
                }
            ]
        }
    ],
    "application_context": {
        "client_configuration": {
            "api": "ORDERS_V2",
            "experience": {
                "entry_point": "PAY_WITH_ALTPAY_KLARNA",
                "payment_method": "PAY_WITH_ALTPAY_KLARNA"
            }
        }
    }
}'
```

#### Sample response

```json lineNumbers
{
    "id": "1ED04520451901600",
    "intent": "AUTHORIZE",
    "status": "PAYER_ACTION_REQUIRED",
    "payment_source": {
        "klarna": {
            "name": {
                "given_name": "John",
                "surname": "Doe"
            },
            "email_address": "customer@email.uk",
            "phone": {
                "country_code": "44",
                "national_number": "7755564318"
            },
            "country_code": "GB",
            "billing_address": {
                "address_line_1": "10 New Burlington Street",
                "admin_area_2": "London",
                "admin_area_1": "Greater London",
                "postal_code": "W1S 3BE",
                "country_code": "GB"
            }
        }
    },
    "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
    "purchase_units": [
        {
            "reference_id": "default",
            "amount": {
                "currency_code": "GBP",
                "value": "30.00",
                "breakdown": {
                    "item_total": {
                        "currency_code": "GBP",
                        "value": "30.00"
                    },
                    "shipping": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "handling": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "tax_total": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "shipping_discount": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    }
                }
            },
            "payee": {
                "merchant_id": "YR8FPJ7TDVD6A"
            },
            "soft_descriptor": "NAILS 1000",
            "items": [
                {
                    "name": "jersey",
                    "unit_amount": {
                        "currency_code": "GBP",
                        "value": "15.00"
                    },
                    "tax": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "quantity": "1",
                    "description": "jersey",
                    "category": "PHYSICAL_GOODS"
                },
                {
                    "name": "jersey",
                    "unit_amount": {
                        "currency_code": "GBP",
                        "value": "15.00"
                    },
                    "tax": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "quantity": "1",
                    "description": "jersey",
                    "category": "PHYSICAL_GOODS"
                }
            ]
        }
    ],
    "links": [
        {
            "href": "https://msmaster1intdev52.qa.paypal.com:18824/v2/checkout/orders/1ED04520451901600",
            "rel": "self",
            "method": "GET"
        },
        {
            "href": "https://msmaster2intdev52.qa.paypal.com/payment/klarna?token=1ED04520451901600",
            "rel": "payer-action",
            "method": "GET"
        }
    ]
}
```

## Multi-step flow [#multi-step-flow]

Use a [valid access token](/api/rest/#3-get-access-token) and send a POST request to `/v2/checkout/orders` with request body parameters including `intent`, `purchase_units` with amount and currency, and `processing_instruction` set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.

On successful order creation, complete the Klarna payment with these steps:

1. **Review order response**: PayPal returns order ID with `CREATED` status and `approve` link
2. **Add payment source details**: Choose one of two options:
   * Send POST request to `/v2/checkout/orders/{order_id}/confirm-payment-source` with complete `payment_source.klarna` object
   * Include payment source details in the authorization call
3. **Redirect your buyer**: Send the buyer to the `approve` URL to complete payment approval
4. **Monitor payment status**: Buyer approves payment and authorization occurs automatically
5. [Capture the payment](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/capture-payment/): Send POST request to `/v2/payments/authorizations/{authorization_id}/capture` with the authorization ID from the order details
6. [Notify the buyer](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/notify-buyer/): Send order confirmation to the buyer

#### Sample request

```text lineNumbers
curl -X POST https://api.sandbox.paypal.com/v2/checkout/orders \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer <ACCESS-TOKEN>' \
  -H 'PayPal-Request-Id: <REQUEST-ID>' \
  -d '{
    "intent": "AUTHORIZE",
    "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
    "purchase_units": [
        {
            "payee": {
                "merchant_id": "YR8FPJ7TDVD6A"
            },
            "amount": {
                "currency_code": "GBP",
                "value": 30,
                "breakdown": {
                    "item_total": {
                        "currency_code": "GBP",
                        "value": 30
                    },
                    "shipping": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "handling": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "tax_total": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "shipping_discount": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    }
                }
            },
            "items": [
                {
                    "name": "jersey",
                    "description": "jersey",
                    "sku": "",
                    "unit_amount": {
                        "currency_code": "GBP",
                        "value": "15.00"
                    },
                    "tax": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "category": "PHYSICAL_GOODS",
                    "quantity": "1"
                },
                {
                    "name": "jersey",
                    "description": "jersey",
                    "sku": "",
                    "unit_amount": {
                        "currency_code": "GBP",
                        "value": "15.00"
                    },
                    "tax": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "category": "PHYSICAL_GOODS",
                    "quantity": "1"
                }
            ]
        }
    ],
    "application_context": {
        "client_configuration": {
            "api": "ORDERS_V2",
            "experience": {
                "entry_point": "PAY_WITH_ALTPAY_KLARNA",
                "payment_method": "PAY_WITH_ALTPAY_KLARNA"
            }
        }
    }
  }'
```

#### Sample response

```json lineNumbers
{
    "id": "7NL35502DK733170V",
    "intent": "AUTHORIZE",
    "status": "CREATED",
    "processing_instruction": "ORDER_COMPLETE_ON_PAYMENT_APPROVAL",
    "purchase_units": [
        {
            "reference_id": "default",
            "amount": {
                "currency_code": "GBP",
                "value": "30.00",
                "breakdown": {
                    "item_total": {
                        "currency_code": "GBP",
                        "value": "30.00"
                    },
                    "shipping": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "handling": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "tax_total": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "shipping_discount": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    }
                }
            },
            "payee": {
                "merchant_id": "YR8FPJ7TDVD6A"
            },
            "items": [
                {
                    "name": "jersey",
                    "unit_amount": {
                        "currency_code": "GBP",
                        "value": "15.00"
                    },
                    "tax": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "quantity": "1",
                    "description": "jersey",
                    "category": "PHYSICAL_GOODS"
                },
                {
                    "name": "jersey",
                    "unit_amount": {
                        "currency_code": "GBP",
                        "value": "15.00"
                    },
                    "tax": {
                        "currency_code": "GBP",
                        "value": "0.00"
                    },
                    "quantity": "1",
                    "description": "jersey",
                    "category": "PHYSICAL_GOODS"
                }
            ]
        }
    ],
    "create_time": "2025-09-23T08:07:51Z",
    "links": [
        {
            "href": "https://api-m.paypal.com/v2/checkout/orders/7NL35502DK733170V",
            "rel": "self",
            "method": "GET"
        },
        {
            "href": "https://api-m.paypal.com/checkoutnow?token=7NL35502DK733170V",
            "rel": "approve",
            "method": "GET"
        },
        {
            "href": "https://api-m.paypal.com/v2/checkout/orders/7NL35502DK733170V",
            "rel": "update",
            "method": "PATCH"
        },
        {
            "href": "https://api-m.paypal.com/v2/checkout/orders/7NL35502DK733170V/authorize",
            "rel": "authorize",
            "method": "POST"
        },
        {
            "href": "https://api-m.paypal.com/v2/checkout/orders/7NL35502DK733170V/confirm-payment-source",
            "rel": "confirm",
            "method": "POST"
        }
    ]
}
```

#### Request parameters

| Parameter name                                                                             | Description                                                                                                                                                                     |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `intent`<br />Required, string                                                             | Indicates whether payment is captured immediately or authorized for later capture.                 For Klarna payments, set to `AUTHORIZE`.<br />                               |
| `processing_instruction` <br />string                                                      | Specifies how the order is processed.<br /><br />                 For automatic authorization flow, exclude this parameter or set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.      |
| `purchase_units`<br />                 Required, array                                     | Lists the items or services the buyer is purchasing in the order.                                                                                                               |
| `purchase_units.amount`<br />                 Required, object                             | Amount of the order and the currency code.<br /><br />                 For supported currencies, see [Supported countries and currencies](/api/rest/#3-get-access-token).<br /> |
| `payment_source`<br />                 object                                              | Payment method used to fund the order. For Klarna payments, include a klarna object with buyer and experience context information.                                              |
| `payment_source.klarna.authorization_context`<br />                 object                 | Payment authorization settings with expiration time.                                                                                                                            |
| `payment_source.klarna.authorization_context.expiration_time`<br />                 string | Timestamp of when the authorization expires, specified in UTC format.                                                                                                           |
| `payment_source.klarna.country_code`<br />                 Required, object                | Country where the buyer is located. Use 2-character ISO 3166-1 alpha-2 country code.                                                                                            |
| `payment_source.klarna.name.given_name`<br />                 Required, object             | Buyer's first name.                                                                                                                                                             |
| `payment_source.klarna.name.surname`<br />                 Required, object                | Buyer's last name.                                                                                                                                                              |
| `payment_source.klarna.billing_address`<br />                 Required, object             | Buyer's billing address information including address lines, city, state, postal code, and country.                                                                             |
| `payment_source.klarna.experience_context`<br />                 Required, object          | Context information for the Klarna payment experience including locale, intent, and acquiring channel.                                                                          |
| `payment_source.klarna.experience_context.locale`<br />                 Required, object   | Locale for the Klarna payment experience. For example, `en-GB`, `en-US`.                                                                                                        |
| `application_context`<br />                 object                                         | Application context for the order. Customizes the buyer experience during the approval process.                                                                                 |
| `application_context.return_url`<br />                 string                              | URL to redirect the buyer after they approve the payment.                                                                                                                       |
| `application_context.cancel_url`<br />                 string                              | URL to redirect the buyer if they cancel the approval.                                                                                                                          |

#### Response parameters

| Parameter name<br />       | Description<br />                                                                                                                                                                                                                                                                                                                                                                                                            |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| id                         | Unique order ID. Use this to track or reference the order in future API calls.                                                                                                                                                                                                                                                                                                                                               |
| status                     | Order status.                 **Possible values**:<br /><br />                  **CREATED**: Order created, awaiting next action**PAYER\_ACTION\_REQUIRED**: Redirect the buyer to Klarna for payment approval**APPROVED**: Buyer approved, ready for authorization**COMPLETED**: Order authorized and completed                  For the full list of possible values, see [status](/api/orders/v2#orders-create-response). |
| links\[].rel: approve      | URL to redirect buyer for payment approval.                  Present when `payment_source` is not specified. Redirect the buyer to this URL for payment approval.                                                                                                                                                                                                                                                            |
| links\[].rel: authorize    | URL to authorize payment.                  After buyer approval, call this endpoint to manually authorize the payment. See authorize payment for details.                                                                                                                                                                                                                                                                    |
| links\[].rel: payer-action | URL to redirect buyer for Klarna authorization.                  Present when `payment_source.klarna` is specified. Redirect the buyer to this URL to complete payment approval on Klarna's platform.                                                                                                                                                                                                                        |
| links\[].rel: confirm      | URL to confirm payment source details for the order.                  Use this endpoint to add or update payment source information before authorization.                                                                                                                                                                                                                                                                    |
