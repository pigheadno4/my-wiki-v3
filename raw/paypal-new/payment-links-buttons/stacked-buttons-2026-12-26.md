<!-- Source URL: https://developer.paypal.com/payment-links-buttons/stacked-buttons.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Stacked buttons
description: Create a PayPal-hosted stacked button with a custom label and get
  ready-to-use HTML and React embed code, using the Payment Links and Buttons
  API.
badges:
  - type: neutral
    text: REST API
---

# Stacked buttons (/payment-links-buttons/stacked-buttons)



Create a stacked button, a PayPal-hosted button (`integration_mode=BUTTON`) that appears in a vertical stack with other funding buttons and carries a label that you choose. Set the label in `customization.stacked.paypal_button.label`. When you include `customization` in the request, the API returns the label in the response. The API also returns HTML and React embed code in `code_snippets.stacked`.

## Before you begin [#before-you-begin]

* Set up a [PayPal business account](https://www.paypal.com/business/open-business-account).
* Select the **Payment Links and Buttons** option in **Apps and Credentials** on the [PayPal Developer Dashboard](https://developer.paypal.com/dashboard/).
* Implement OAuth 2.0 to get an access token for each API call.

## Field reference [#field-reference]

| Field                                       | Used in           | Type            | Description                                                                                                                                                                                                   |
| ------------------------------------------- | ----------------- | --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `customization.stacked.paypal_button.label` | Request, response | `string`        | Sets the button label. Valid values are `paypal`, `checkout`, `buynow`, and `pay`. The value must be lowercase. This field is required when you include `customization`.                                      |
| `code_snippets.stacked[]`                   | Response          | `array<object>` | Contains the embed code for the button. The API returns one entry for each framework.                                                                                                                         |
| `code_snippets.stacked[].framework`         | Response          | `string`        | Identifies the framework for the embed code. Possible values are `HTML` and `REACT`.                                                                                                                          |
| `code_snippets.stacked[].head`              | Response          | `string`        | Contains the SDK `<script>` tag to add to your page head. The API resolves the `client-id`, `currency`, and funding parameters. The samples on this page show `YOUR_CLIENT_ID` instead of the resolved value. |
| `code_snippets.stacked[].button_placement`  | Response          | `string`        | Contains the container `div` and the `paypal.HostedButtons(...).render(...)` call that displays the button.                                                                                                   |

## Create a stacked button (`POST`) [#create-a-stacked-button-post]

Endpoint: `POST /v1/checkout/payment-resources`

### Request [#request]

The following sample request creates a stacked button that uses the `checkout` label.

```bash [expandable]
curl -X POST 'https://api-m.sandbox.paypal.com/v1/checkout/payment-resources' \
 -H 'Authorization: Bearer ACCESS-TOKEN' \
 -H 'PayPal-Request-Id: UNIQUE-REQUEST-ID' \
 -H 'Accept: application/json' \
 -H 'Content-Type: application/json' \
 -d '{
    "type": "BUY_NOW",
    "integration_mode": "BUTTON",
    "line_items": [
        {
            "name": "Example Vendor",
            "unit_amount": { "currency_code": "USD", "value": "25.00" }
        }
    ],
    "customization": {
        "stacked": {
            "paypal_button": { "label": "checkout" }
        }
    }
}'
```

### Response [#response]

The API returns HTTP status `201 Created`. Add the `head` value to your page head and the `button_placement` value where you want the button to appear.

```json [expandable]
{
  "id": "PLB-22M9UHEJUZMZ",
  "integration_mode": "BUTTON",
  "type": "BUY_NOW",
  "reusable": "MULTIPLE",
  "line_items": [
    {
      "name": "Example Vendor",
      "unit_amount": { "currency_code": "USD", "value": "25.00" },
      "collect_shipping_address": true
    }
  ],
  "status": "ACTIVE",
  "create_time": "2026-11-20T18:47:10Z",
  "update_time": "2026-11-20T18:47:10Z",
  "links": [
    {
      "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-22M9UHEJUZMZ",
      "rel": "self",
      "method": "GET"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-22M9UHEJUZMZ",
      "rel": "replace",
      "method": "PUT"
    },
    {
      "href": "https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-22M9UHEJUZMZ",
      "rel": "delete",
      "method": "DELETE"
    },
    {
      "href": "https://www.sandbox.paypal.com/ncp/payment/PLB-22M9UHEJUZMZ",
      "rel": "payment_link",
      "method": "GET"
    }
  ],
  "code_snippets": {
    "stacked": [
      {
        "framework": "HTML",
        "head": "<script src='https://www.sandbox.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=hosted-buttons&enable-funding=venmo&currency=USD'></script>",
        "button_placement": "<div id='paypal-container-PLB-22M9UHEJUZMZ'></div><script>paypal.HostedButtons({hostedButtonId: 'PLB-22M9UHEJUZMZ'}).render('#paypal-container-PLB-22M9UHEJUZMZ')</script>"
      },
      {
        "framework": "REACT",
        "head": "<script src='https://www.sandbox.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=hosted-buttons&enable-funding=venmo&currency=USD' crossorigin='anonymous' defer></script>",
        "button_placement": "<div id='paypal-container-PLB-22M9UHEJUZMZ'></div><script>document.addEventListener('DOMContentLoaded', (event) => {paypal.HostedButtons({hostedButtonId: 'PLB-22M9UHEJUZMZ'}).render('#paypal-container-PLB-22M9UHEJUZMZ')})</script>"
      }
    ]
  },
  "customization": {
    "stacked": {
      "paypal_button": { "label": "checkout" }
    }
  }
}
```

## Get stacked button details (`GET`) [#get-stacked-button-details-get]

Endpoint: `GET /v1/checkout/payment-resources/{id}`

### Request [#request-1]

```bash
curl -X GET 'https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-QK7RM2VDXH93' \
 -H 'Authorization: Bearer ACCESS-TOKEN' \
 -H 'Accept: application/json'
```

### Response [#response-1]

The API returns HTTP status `200 OK` with the same shape as the create response. The following response omits `code_snippets` and `links`. The API regenerates `code_snippets` on each request, so the SDK URL always reflects the current configuration and your resolved `client-id`.

```json [expandable]
{
  "id": "PLB-QK7RM2VDXH93",
  "integration_mode": "BUTTON",
  "type": "BUY_NOW",
  "status": "ACTIVE",
  "line_items": [
    {
      "name": "Example Vendor",
      "unit_amount": { "currency_code": "USD", "value": "25.00" }
    }
  ],
  "customization": {
    "stacked": {
      "paypal_button": { "label": "checkout" }
    }
  },
  "create_time": "2026-09-29T05:31:08Z",
  "update_time": "2026-09-29T05:31:08Z"
}
```

## Update the label (`PUT`) [#update-the-label-put]

Endpoint: `PUT /v1/checkout/payment-resources/{id}`

The `PUT` method is a full replace. If you omit `customization`, the API clears the label.

### Request [#request-2]

The following sample request changes the label to `buynow` and keeps the other values unchanged.

```bash [expandable]
curl -X PUT 'https://api-m.sandbox.paypal.com/v1/checkout/payment-resources/PLB-QK7RM2VDXH93' \
 -H 'Authorization: Bearer ACCESS-TOKEN' \
 -H 'Accept: application/json' \
 -H 'Content-Type: application/json' \
 -d '{
    "type": "BUY_NOW",
    "integration_mode": "BUTTON",
    "line_items": [
        {
            "name": "Example Vendor",
            "unit_amount": { "currency_code": "USD", "value": "25.00" }
        }
    ],
    "customization": {
        "stacked": {
            "paypal_button": { "label": "buynow" }
        }
    }
}'
```

### Response [#response-2]

The API returns HTTP status `204 No Content` with no response body. To confirm the update, call [`GET /v1/checkout/payment-resources/{id}`](#get-stacked-button-details-get) with the button ID.

## Errors [#errors]

| Scenario                                                                                                   | Status | Issue                     | Field                                        |
| ---------------------------------------------------------------------------------------------------------- | ------ | ------------------------- | -------------------------------------------- |
| The request sends `customization` with `integration_mode` set to `LINK`.                                   | `422`  | `INVALID_PARAMETER_VALUE` | `/customization`                             |
| The request includes `customization` but the label is missing or blank, or the field name is misspelled.   | `422`  | `MISSING_REQUIRED_FIELD`  | `/customization/stacked/paypal_button/label` |
| The label isn't one of `paypal`, `checkout`, `buynow`, or `pay`, or it uses uppercase, such as `CHECKOUT`. | `400`  | `INVALID_PARAMETER_VALUE` | `/customization/stacked/paypal_button/label` |

The following example shows the response for an unsupported label.

```json
{
  "name": "INVALID_REQUEST",
  "message": "Request is not well-formed, syntactically incorrect, or violates schema.",
  "debug_id": "e40b7c2185da6",
  "details": [
    {
      "field": "/customization/stacked/paypal_button/label",
      "value": "invalidlabel",
      "location": "body",
      "issue": "INVALID_PARAMETER_VALUE",
      "description": "the value of a field is invalid."
    }
  ],
  "links": []
}
```

For general error handling, see [Common errors](/api/errors/overview).
