<!-- Source URL: https://developer.paypal.com/payment-links-buttons/cross-sells.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Cross-sells
description: Offer up to 5 related products at the moment a buyer is ready to
  pay by attaching related payment links to a payment link, using the Payment
  Links and Buttons API.
badges:
  - type: neutral
    text: REST API
---

# Cross-sells (/payment-links-buttons/cross-sells)



Use the `cross_sells` field to attach up to 5 other payment links to a payment link. Your integration can then show related products without a second API call. The request takes a flat array of payment link IDs. The response expands each ID into an object that includes the referenced payment link's HATEOAS links.

## Before you begin [#before-you-begin]

* Set up a [PayPal business account](https://www.paypal.com/business/open-business-account).
* Select the **Payment Links and Buttons** option in **Apps and Credentials** on the [PayPal Developer Dashboard](https://developer.paypal.com/dashboard/).
* Implement OAuth 2.0 to get an access token for each API call.
* Create the payment links you want to reference. Each one must be `ACTIVE`, use the same currency, and belong to the same seller as the primary payment link.

## How cross-sells work [#how-cross-sells-work]

* The API supports cross-sells only when `integration_mode` is `LINK`.
* You can add up to 5 IDs. The API preserves the order of the array.
* Referenced payment links must have `integration_mode` set to `LINK`.
* The `PUT` method replaces the entire cross-sell set. To clear all cross-sells, send `"cross_sells": []` or omit the field.

## Field reference [#field-reference]

| Field                       | Used in                  | Type            | Description                                                                                                                |
| --------------------------- | ------------------------ | --------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `cross_sells`               | Request (`POST`, `PUT`)  | `array<string>` | Contains the IDs of the payment links to attach. You can include up to 5 IDs.                                              |
| `cross_sells`               | Response (`POST`, `GET`) | `array<object>` | Contains the expanded references. The API omits this field when the array is empty.                                        |
| `cross_sells[].resource_id` | Response                 | `string`        | Identifies the referenced payment link.                                                                                    |
| `cross_sells[].links`       | Response                 | `array<object>` | Contains the HATEOAS links for the referenced payment link. The links are `self`, `replace`, `delete`, and `payment_link`. |

## Create a payment link with cross-sells (`POST`) [#create-a-payment-link-with-cross-sells-post]

Endpoint: `POST /v1/checkout/payment-resources`

### Request [#request]

The following sample request creates a payment link for a variant-priced item and attaches two existing payment links as cross-sells.

```bash [expandable]
curl -X POST 'https://api-m.sandbox.paypal.com/v1/checkout/payment-resources' \
 -H 'Authorization: Bearer ACCESS-TOKEN' \
 -H 'PayPal-Request-Id: UNIQUE-REQUEST-ID' \
 -H 'Accept: application/json' \
 -H 'Content-Type: application/json' \
 -d '{
    "type": "BUY_NOW",
    "integration_mode": "LINK",
    "return_url": "https://www.example.com",
    "line_items": [
        {
            "name": "Example Vendor",
            "description": "Artisanal sausage and burger",
            "variants": {
                "dimensions": [
                    {
                        "name": "Type",
                        "primary": true,
                        "options": [
                            {
                                "label": "Chicken",
                                "unit_amount": { "currency_code": "USD", "value": "15.00" }
                            },
                            {
                                "label": "Beef",
                                "unit_amount": { "currency_code": "USD", "value": "15.00" }
                            }
                        ]
                    }
                ]
            },
            "collect_shipping_address": true,
            "adjustable_quantity": { "maximum": 10 }
        }
    ],
    "cross_sells": ["PLB-349EPG3WVS4Z", "PLB-M36HSJWGVMHK"]
}'
```

### Response [#response]

The API returns HTTP status `201 Created`. Each entry in `cross_sells` includes the links of the referenced payment link. Use the URL in `payment_link` to render a tile that sends the buyer to that payment link.

```json [expandable]
{
  "id": "PLB-AZKN7S3DBA6C",
  "integration_mode": "LINK",
  "type": "BUY_NOW",
  "reusable": "MULTIPLE",
  "return_url": "https://www.example.com",
  "line_items": [
    {
      "name": "Example Vendor",
      "description": "Artisanal sausage and burger",
      "collect_shipping_address": true,
      "variants": {
        "dimensions": [
          {
            "name": "Type",
            "primary": true,
            "options": [
              {
                "label": "Chicken",
                "unit_amount": { "currency_code": "USD", "value": "15.00" }
              },
              {
                "label": "Beef",
                "unit_amount": { "currency_code": "USD", "value": "15.00" }
              }
            ]
          }
        ]
      },
      "adjustable_quantity": { "maximum": 10 }
    }
  ],
  "status": "ACTIVE",
  "create_time": "2026-09-29T05:14:22Z",
  "update_time": "2026-09-29T05:14:22Z",
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-AZKN7S3DBA6C",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-AZKN7S3DBA6C",
      "rel": "replace",
      "method": "PUT"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-AZKN7S3DBA6C",
      "rel": "delete",
      "method": "DELETE"
    },
    {
      "href": "https://www.sandbox.paypal.com/ncp/payment/PLB-AZKN7S3DBA6C",
      "rel": "payment_link",
      "method": "GET"
    }
  ],
  "cross_sells": [
    {
      "resource_id": "PLB-349EPG3WVS4Z",
      "links": [
        {
          "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-349EPG3WVS4Z",
          "rel": "self",
          "method": "GET"
        },
        {
          "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-349EPG3WVS4Z",
          "rel": "replace",
          "method": "PUT"
        },
        {
          "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-349EPG3WVS4Z",
          "rel": "delete",
          "method": "DELETE"
        },
        {
          "href": "https://www.sandbox.paypal.com/ncp/payment/PLB-349EPG3WVS4Z",
          "rel": "payment_link",
          "method": "GET"
        }
      ]
    },
    {
      "resource_id": "PLB-M36HSJWGVMHK",
      "links": [
        {
          "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-M36HSJWGVMHK",
          "rel": "self",
          "method": "GET"
        },
        {
          "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-M36HSJWGVMHK",
          "rel": "replace",
          "method": "PUT"
        },
        {
          "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-M36HSJWGVMHK",
          "rel": "delete",
          "method": "DELETE"
        },
        {
          "href": "https://www.sandbox.paypal.com/ncp/payment/PLB-M36HSJWGVMHK",
          "rel": "payment_link",
          "method": "GET"
        }
      ]
    }
  ]
}
```

## Get payment link details (`GET`) [#get-payment-link-details-get]

Endpoint: `GET /v1/checkout/payment-resources/{id}`

### Request [#request-1]

```bash
curl -X GET 'https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-AZKN7S3DBA6C' \
 -H 'Authorization: Bearer ACCESS-TOKEN' \
 -H 'Accept: application/json'
```

### Response [#response-1]

The API returns HTTP status `200 OK` and re-resolves every cross-sell reference. The following abridged response omits `links` and the line item details, and shows only the `self` and `payment_link` links of each cross-sell. `PLB-M36HSJWGVMHK` was deleted after the payment link was created, so the API returns only `PLB-349EPG3WVS4Z`. The API doesn't return an error or a placeholder for a deleted link, so the `cross_sells` array can have fewer entries than the array you sent.

```json [expandable]
{
  "id": "PLB-AZKN7S3DBA6C",
  "integration_mode": "LINK",
  "type": "BUY_NOW",
  "status": "ACTIVE",
  "line_items": [{ "name": "Example Vendor" }],
  "cross_sells": [
    {
      "resource_id": "PLB-349EPG3WVS4Z",
      "links": [
        {
          "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-349EPG3WVS4Z",
          "rel": "self",
          "method": "GET"
        },
        {
          "href": "https://www.sandbox.paypal.com/ncp/payment/PLB-349EPG3WVS4Z",
          "rel": "payment_link",
          "method": "GET"
        }
      ]
    }
  ]
}
```

## List payment links (`GET`) [#list-payment-links-get]

Endpoint: `GET /v1/checkout/payment-resources`

The list response includes the expanded `cross_sells` array for each payment link on the page. The API resolves all cross-sell IDs on the page in a single batch read.

```bash
curl -X GET 'https://api-m.sandbox.paypal.com/v1/checkout/payment-resources?page_size=10' \
 -H 'Authorization: Bearer ACCESS-TOKEN' \
 -H 'Accept: application/json'
```

### Response [#response-2]

The API returns HTTP status `200 OK`. The following abridged response omits `links` and the line item details, and shows one payment link with an expanded cross-sell. Each cross-sell shows only its `self` and `payment_link` links.

```json [expandable]
{
  "resources": [
    {
      "id": "PLB-AZKN7S3DBA6C",
      "integration_mode": "LINK",
      "type": "BUY_NOW",
      "status": "ACTIVE",
      "line_items": [{ "name": "Example Vendor" }],
      "create_time": "2026-09-29T05:14:22Z",
      "update_time": "2026-09-29T05:14:22Z",
      "cross_sells": [
        {
          "resource_id": "PLB-349EPG3WVS4Z",
          "links": [
            {
              "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-349EPG3WVS4Z",
              "rel": "self",
              "method": "GET"
            },
            {
              "href": "https://www.sandbox.paypal.com/ncp/payment/PLB-349EPG3WVS4Z",
              "rel": "payment_link",
              "method": "GET"
            }
          ]
        }
      ]
    }
  ],
  "total_items": 1,
  "total_pages": 1,
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources?page_size=10",
      "rel": "self",
      "method": "GET"
    }
  ]
}
```

## Update cross-sells (`PUT`) [#update-cross-sells-put]

Endpoint: `PUT /v1/checkout/payment-resources/{id}`

The `PUT` method is a full replace, so the `cross_sells` array replaces the existing set instead of merging with it.

### Replace the cross-sells [#replace-the-cross-sells]

The following request replaces the existing cross-sells with a single reference. The request repeats the original payment link fields because `PUT` replaces the whole resource.

```bash [expandable]
curl -X PUT 'https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-AZKN7S3DBA6C' \
 -H 'Authorization: Bearer ACCESS-TOKEN' \
 -H 'Accept: application/json' \
 -H 'Content-Type: application/json' \
 -d '{
    "type": "BUY_NOW",
    "integration_mode": "LINK",
    "return_url": "https://www.example.com",
    "line_items": [
        {
            "name": "Example Vendor",
            "description": "Artisanal sausage and burger",
            "variants": {
                "dimensions": [
                    {
                        "name": "Type",
                        "primary": true,
                        "options": [
                            {
                                "label": "Chicken",
                                "unit_amount": { "currency_code": "USD", "value": "15.00" }
                            },
                            {
                                "label": "Beef",
                                "unit_amount": { "currency_code": "USD", "value": "15.00" }
                            }
                        ]
                    }
                ]
            },
            "collect_shipping_address": true,
            "adjustable_quantity": { "maximum": 10 }
        }
    ],
    "cross_sells": ["PLB-MKVNQHFWMPW6"]
}'
```

The API returns HTTP status `204 No Content`.

### Clear all cross-sells [#clear-all-cross-sells]

To remove all cross-sells, send an empty `cross_sells` array. Omitting the field has the same effect. As in the previous request, repeat the original payment link fields.

```bash [expandable]
curl -X PUT 'https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-AZKN7S3DBA6C' \
 -H 'Authorization: Bearer ACCESS-TOKEN' \
 -H 'Accept: application/json' \
 -H 'Content-Type: application/json' \
 -d '{
    "type": "BUY_NOW",
    "integration_mode": "LINK",
    "return_url": "https://www.example.com",
    "line_items": [
        {
            "name": "Example Vendor",
            "description": "Artisanal sausage and burger",
            "variants": {
                "dimensions": [
                    {
                        "name": "Type",
                        "primary": true,
                        "options": [
                            {
                                "label": "Chicken",
                                "unit_amount": { "currency_code": "USD", "value": "15.00" }
                            },
                            {
                                "label": "Beef",
                                "unit_amount": { "currency_code": "USD", "value": "15.00" }
                            }
                        ]
                    }
                ]
            },
            "collect_shipping_address": true,
            "adjustable_quantity": { "maximum": 10 }
        }
    ],
    "cross_sells": []
}'
```

The API returns HTTP status `204 No Content`.

## Errors [#errors]

Cross-sell failures return HTTP status `422 Unprocessable Entity` with the standard PayPal error envelope.

* Request-level errors fail fast on the `cross_sells` field. The API returns only the first error.
* Per-reference errors are reported on the indexed field, such as `cross_sells[0]`. One response can include several of these errors.

| Issue                             | Field            | Cause                                                                    |
| --------------------------------- | ---------------- | ------------------------------------------------------------------------ |
| `BUTTON_CROSS_SELL_NOT_SUPPORTED` | `cross_sells`    | The primary payment link uses `integration_mode` `BUTTON`.               |
| `CROSS_MERCHANT_REFERENCE`        | `cross_sells[i]` | The referenced payment link belongs to a different merchant.             |
| `CROSS_SELLS_LIMIT_EXCEEDED`      | `cross_sells`    | The array has more than 5 IDs.                                           |
| `CROSS_SELL_BUTTON_NOT_SUPPORTED` | `cross_sells[i]` | The referenced payment link uses `integration_mode` `BUTTON`.            |
| `CURRENCY_MISMATCH`               | `cross_sells[i]` | The referenced payment link uses a different currency.                   |
| `DUPLICATE_ID_IN_CROSS_SELLS`     | `cross_sells`    | The same ID appears more than once.                                      |
| `INACTIVE_RESOURCE`               | `cross_sells[i]` | The referenced payment link isn't `ACTIVE`.                              |
| `PARTNER_ISOLATION_VIOLATION`     | `cross_sells[i]` | The reference crosses a partner boundary that your account can't access. |
| `RESOURCE_NOT_FOUND`              | `cross_sells[i]` | The referenced payment link doesn't exist.                               |
| `SELF_REFERENCE_NOT_ALLOWED`      | `cross_sells`    | The array includes the ID of the payment link being created or updated.  |

The following example shows a response with per-reference errors.

```json [expandable]
{
  "name": "UNPROCESSABLE_ENTITY",
  "message": "The requested action could not be performed, semantically incorrect, or failed business validation.",
  "debug_id": "5f30ab6d81c92",
  "details": [
    {
      "field": "cross_sells[0]",
      "value": "PLB-DOESNOTEXIST",
      "issue": "RESOURCE_NOT_FOUND",
      "description": "One or more cross-sell resource IDs were not found."
    },
    {
      "field": "cross_sells[1]",
      "value": "PLB-EUR4KDNWR2TC",
      "issue": "CURRENCY_MISMATCH",
      "description": "All cross_sells IDs must have the same currency as the primary resource."
    }
  ],
  "links": []
}
```

For general error handling, see [Common errors](/api/errors/overview).
