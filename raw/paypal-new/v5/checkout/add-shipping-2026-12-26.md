<!-- Source URL: https://developer.paypal.com/v5/checkout/add-shipping.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Shipping module
description: Allow buyers to update their shipping information by supporting
  merchant-provided shipping options and changes to the shipping address during
  checkout.
---

# Shipping module (/v5/checkout/add-shipping)



## Overview [#overview]

The shipping module presents shipping details to a buyer during the Pay with PayPal and Pay with Venmo flow. The merchant has several options available for controlling how shipping addresses and shipping options are handled. The server-side shipping callbacks allow
you to update the shipping and order amount information as buyers make changes on the review page.

### Merchant and buyer interaction [#merchant-and-buyer-interaction]

Buyers can use the shipping module to specify the shipping address and shipping options on the review page. The system sends a callback to the merchant's URL with the updated shipping information.

When the buyer provides their shipping address, a callback is sent to the merchant server with the buyer's address using the server-side shipping callbacks. In response, the merchant can send the shipping options and updated order
cost amounts.

You can use server-side callbacks to:

* Verify that you support the shipping method.
* Update shipping costs.
* Change line items in the cart.
* Inform the buyer that you do not support their shipping method.

> **Info:** While both server-side and client-side callbacks are possible, it is generally recommended to use server-side callbacks, as client-side callbacks may not be available in all situations. For example, client-side callbacks using JS-SDK are designed primarily for web-based integrations and are incompatible with Venmo. They may not be suitable for native mobile applications that often require different APIs or SDKs tailored for mobile platforms.

The following sample PayPal and Venmo review pages show a buyer's shipping address and options:

<img src="https://www.paypalobjects.com/devdoc/ShipModPWVReviewUpdates.png" alt="image" />

## How it works [#how-it-works]

The shipping address and options callback process involves the following steps:

1. A buyer clicks on the PayPal or Venmo button displayed on the merchant site.
2. The merchant makes a Create Order API request to set up the flow, including the parameters needed to enable the server-side callbacks.
3. The buyer is taken to the flow where they are authenticated and shown the review page.
4. A server-side callback is created to the merchant's server with the default shipping address from the buyer's wallet.
5. The merchant processes the callback and responds with shipping options for the address and updated order amount.
6. The review page updates to reflect the merchant's revised order amount and shipping options.
7. If the buyer changes the shipping address or shipping options, a callback is made to the merchant. The merchant's response updates the review page.
8. The buyer clicks the pay button on the review page to complete the transaction, which is returned to the merchant.
9. The merchant may make a Show Order Details API call to get the final order information and verify it still matches the information in their system.
10. The merchant captures the order to complete the transaction.

## Create order [#create-order]

Use the Orders v2 API [Create Order](/api/orders/v2/orders-create) request to set up the flow used by the buyer to approve a transaction. Both Pay with PayPal and Pay with Venmo support the shipping module. The request can utilize either `payment_source:paypal` or `payment_source:venmo`. There are several
ways to determine how the shipping address and options are displayed on the review page and which events create callbacks when the buyer interacts with them.

### Enabling server-side callbacks [#enabling-server-side-callbacks]

The `payment_source.*.experience_context.order_update_callback_config` object is used to enable and configure server-side callbacks during the flow. The `callback_url` field specifies the endpoint on your
servers where the callback request is sent. The `callback_events` array specifies which callback events you support. The flow supports the following events:

* `SHIPPING_ADDRESS`: This event happens when the review page loads for the first time and when the buyer changes their shipping address. We recommend merchants to subscribe only to `SHIPPING_ADDRESS`. Thi requires a merchant to respond with all the shipping options and amounts calculated on the initial callback. Since all options have been returned, the merchant callback does not have to be called when the selection option changes. This method reduces delays and the number of requests.

* `SHIPPING_OPTIONS`: This event happens when the buyer selects new shipping options and when they change shipping options. We recommend merchants subscribe to this if they want to be notified or need to recalculate amounts with their callback URL when a selected shipping option changes for the current address. If `SHIPPING_OPTIONS` is not needed by the merchant, they should subscribe to `SHIPPING_ADDRESS`.

### Configuring shipping preferences [#configuring-shipping-preferences]

The shipping preference is set using the `payment_source.*.experience_context.shipping_preference` field. There are 3 possible values:

* `GET_FROM_FILE`: This default preference retrieves the customer-provided shipping address from their wallet.
* `NO_SHIPPING`: This option removes the shipping address information from the review page and the API response. However, the `shipping.phone_number` and `shipping.email_address` fields are returned for digital goods delivery.
* `SET_PROVIDED_ADDRESS`: The review page shows the shipping address provided by the merchant in the create order request. The buyer cannot change this address on the review page. If the merchant does not pass an address, the buyer can choose the address on the review page.

If you do not pass a shipping preference, the default behavior is `GET_FROM_FILE`. The review page shows the default shipping address from the buyer's wallet. The buyer can select a different shipping address from
their wallet or add a new address. Callbacks happen if the shipping preference is `GET_FROM_FILE`.

### Passing a shipping address [#passing-a-shipping-address]

If you have a shipping address from the buyer, pass it to Pay with PayPal or Pay with Venmo on the create order request. If you pass a shipping address with a shipping preference of `GET_FROM_FILE`, it will display on the review page, where the buyer can change the shipping address. You can use the shipping preference `SET_PROVIDED_ADDRESS` to prevent the buyer from changing the shipping address on the review page.
If your transaction does not involve shipping, you can pass the shipping preference `NO_SHIPPING` and no shipping information will be displayed on the review page.

Here is a sample Create Order API request to a merchant with a callback config for Pay with PayPal (`payment_source:paypal`) and Pay with Venmo (`payment_source:venmo`).

#### Pay with PayPal

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Request-Id: REQUEST-ID' \
  -d '{
      "intent": "CAPTURE", "payment_source": {
        "paypal": {
          "experience_context": {
            "user_action": "PAY_NOW",
            "shipping_preference": "GET_FROM_FILE",
            "return_url": "https://example.com/returnUrl",
            "cancel_url": "https://example.com/cancelUrl",
            "order_update_callback_config": {
              "callback_events": ["SHIPPING_ADDRESS", "SHIPPING_OPTIONS"],
              "callback_url": "https://example.com/orders?cart_id=h98h98h&session_id=89h788fg8"
            }
          }
        }
      }, "purchase_units": [{
        "reference_id": "d9f80740-38f0-11e8-b467-0ed5f89f718b",
        "items": [{
          "name": "T-Shirt",
          "description": "Super Fresh Shirt",
          "unit_amount": {
            "currency_code": "USD",
            "value": "50.00"
          },
          "quantity": "1",
          "category": "PHYSICAL_GOODS",
          "sku": "sku01",
          "image_url": "https://example.com/static/images/items/1/tshirt_green.jpg",
          "url": "https://example.com/url-to-the-item-being-purchased-1",
          "upc": {
            "type": "UPC-A",
            "code": "123456789012"
          }
        }, {
          "name": "Shoes",
          "description": "Running, Size 10.5",
          "sku": "sku02",
          "unit_amount": {
            "currency_code": "USD",
            "value": "25.00"
          },
          "quantity": "2",
          "category": "PHYSICAL_GOODS",
          "image_url": "https://example.com/static/images/items/1/shoes_running.jpg",
          "url": "https://example.com/url-to-the-item-being-purchased-2",
          "upc": {
            "type": "UPC-A",
            "code": "987654321012"
          }
        }],
        "amount": {
          "currency_code": "USD",
          "value": "100.00",
          "breakdown": {
            "item_total": {
              "currency_code": "USD",
              "value": "100.00"
            }
          }
        }
      }]
    }'
```

#### Pay with Venmo

```text lineNumbers
curl -v -X POST https://api-m.sandbox.paypal.com/v2/checkout/orders \
  -H 'Content-Type: application/json' \
  -H 'Authorization: Bearer ACCESS-TOKEN' \
  -H 'PayPal-Request-Id: REQUEST-ID' \
  -d '{
      "intent": "CAPTURE", "payment_source": {
        "venmo": {
          "experience_context": {
            "user_action": "PAY_NOW",
            "shipping_preference": "GET_FROM_FILE",
            "return_url": "https://example.com/returnUrl",
            "cancel_url": "https://example.com/cancelUrl",
            "order_update_callback_config": {
              "callback_events": ["SHIPPING_ADDRESS", "SHIPPING_OPTIONS"],
              "callback_url": "https://example.com/orders?cart_id=h98h98h&session_id=89h788fg8"
            }
          }
        }
      }, "purchase_units": [{
        "reference_id": "d9f80740-38f0-11e8-b467-0ed5f89f718b",
        "items": [{
          "name": "T-Shirt",
          "description": "Super Fresh Shirt",
          "unit_amount": {
            "currency_code": "USD",
            "value": "50.00"
          },
          "quantity": "1",
          "category": "PHYSICAL_GOODS",
          "sku": "sku01",
          "image_url": "https://example.com/static/images/items/1/tshirt_green.jpg",
          "url": "https://example.com/url-to-the-item-being-purchased-1",
          "upc": {
            "type": "UPC-A",
            "code": "123456789012"
          }
        }, {
          "name": "Shoes",
          "description": "Running, Size 10.5",
          "sku": "sku02",
          "unit_amount": {
            "currency_code": "USD",
            "value": "25.00"
          },
          "quantity": "2",
          "category": "PHYSICAL_GOODS",
          "image_url": "https://example.com/static/images/items/1/shoes_running.jpg",
          "url": "https://example.com/url-to-the-item-being-purchased-2",
          "upc": {
            "type": "UPC-A",
            "code": "987654321012"
          }
        }],
        "amount": {
          "currency_code": "USD",
          "value": "100.00",
          "breakdown": {
            "item_total": {
              "currency_code": "USD",
              "value": "100.00"
            }
          }
        }
      }]
    }'
```

## Server-side shipping callbacks [#server-side-shipping-callbacks]

The Server-Side Callback API request to a merchant is consistent with GET orders and includes selected addresses and options outside of the order object.

* Sending order data is structurally similar to making a GET request.
* Updated shipping addresses and options separately sent from the order to avoid confusion.
* If the address or option is incomplete, it will not be set in order to prevent misunderstandings.
* The cart identifier will be embedded in the callback URL if merchants cannot associate their shopping cart with the order.
* Merchants with client-side shopping carts should include item details when they create the order for server-side shipping callbacks.

### Callback request to merchant for shipping address event [#callback-request-to-merchant-for-shipping-address-event]

The following sample is a server-side callback request to the merchant for a shipping event. The callback identifies the order, `shipping_address`, `shipping_option` and `purchase_units`.

> **Warning:** The initial callback to the merchant does not include the `"shipping_option"` section.

```json lineNumbers
{
  "id": "5O190127TN364715T",
  "shipping_address": {
    "country_code": "US",
    "admin_area_1": "TX",
    "admin_area_2": "Dallas",
    "postal_code": "75001"
  },
  "shipping_option": {
    "id": "2",
    "amount": {
      "currency_code": "USD",
      "value": "20.00"
    },
    "type": "SHIPPING",
    "label": "Free Shipping"
  },
  "purchase_units": [{
    "reference_id": "d9f80740-38f0-11e8-b467-0ed5f89f718b",
    "amount": {
      "currency_code": "USD",
      "value": "100.00"
    }
  }]
}
```

### Callback request fields [#callback-request-fields]

| **Field**<br />          | **Description**<br />                                                                                                          | **Data type**<br /> |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------ | ------------------- |
| `id`<br />               | Unique identifier for the shipping order. For example, `5O190127TN364715T`.<br />                                              | string<br />        |
| `shipping_address`<br /> | Shipping address information. Includes `country_code`, `admin_area_1`, `admin_area_2`, and `postal_code`.<br />                | object<br />        |
| `country_code`<br />     | Identifies the shipping address country. For example, `US`.<br />                                                              | string<br />        |
| `admin_area_1`<br />     | Identifies the shipping address state or region. For example, `TX`.<br />                                                      | string<br />        |
| `admin_area_2`<br />     | Identifies the shipping address, city, or municipality. For example, `Dallas`.<br />                                           | string<br />        |
| `postal_code`<br />      | Identifies the postal code. For example, `7500`.<br />                                                                         | number<br />        |
| `shipping_option`<br />  | Shipping option information. Includes `id`, `amount`, `type`, `label`, and `selected`.<br />                                   | string<br />        |
| `selected`<br />         | Determines which option is selected by default. Possible values are `true` or `false`                                          | boolean<br />       |
| `id`<br />               | Indicates the type of shipping option. For example, `2`.<br />                                                                 | number<br />        |
| `amount`<br />           | Shipping option amount. Includes `currency_code` and `value`.<br />                                                            | object<br />        |
| `currency_code`<br />    | Indicates the type of currency. For example, `USD`.<br />                                                                      | string<br />        |
| `value`<br />            | String denoting the purchase price and shipping option price, formatted as `X.XX`. For example, `2.00`.<br />                  | number<br />        |
| `type`<br />             | An enum that indicates the type of shipping. For example, `SHIPPING` or `PICKUP`.<br />                                        | string<br />        |
| `label`<br />            | Dropdown menu option selected by the buyer. Indicates whether the shipping is free or not. For example, `Free Shipping`.<br /> | string<br />        |
| `purchase_units`<br />   | Defines the purchase unit. Includes `reference_id` and `amount`.<br />                                                         | object<br />        |
| `reference_id`<br />     | Identifier associated with the purchase units. For example, `d9f80740-38f0-11e8-b467-0ed5f89f718b`.<br />                      | string<br />        |

## Merchant response [#merchant-response]

The merchant response to a server-side callback request is similar to an order. A change to the customer's shipping address or options can affect the following fields within the data structure:

* `purchase_units[].shipping.options` represent the shipping modules associated with the purchase units within the order. The purchase order field includes contact and delivery information, including phone number, account email address, order ID, and reference ID.
* `purchase_units[].amount` represents the purchase unit amount in the order.

Buyer changes can be managed through one of the following approaches:

* Asking the merchant to return an updated order limited to the fields that can be changed.
* Asking the merchant to return a list of patch operations.

### Merchant success response [#merchant-success-response]

When the order request is acceptable, the merchant responds with a success message that contains amount and shipping option changes.

#### When you return updated amounts in a callback response, ensure the amounts are internally consistent and match your Order/Cart totals: [#when-you-return-updated-amounts-in-a-callback-response-ensure-the-amounts-are-internally-consistent-and-match-your-ordercart-totals]

* Shipping amount must match the selected shipping option. If you return `purchase_units[].shipping_options`, then the shipping cost in the breakdown (`purchase_units[].amount.breakdown.shipping.value`) must equal `purchase_units[].shipping_options[].amount.value` for the option where `selected = true`.
* Purchase unit total must equal the breakdown sum. `purchase_units[].amount.value` must equal the sum of the amounts you provide in `purchase_units[].amount.breakdown`.
* Item and tax totals must match your Order/Cart. `purchase_units[].amount.breakdown.item_total` and `purchase_units[].amount.breakdown.tax_total` must match the corresponding item and tax totals in your Order/Cart (the values you calculated for the buyer).
* Currency code must match. The `currency_code` for each corresponding amount in both your Order or Cart and the shipping callback response must be the same. This includes all amounts under `purchase_units[].amount` (such as value and all breakdown fields) and any `shipping_options[].amount`.

Here is a sample HTTP `200 OK` callback response from a merchant with shipping options and amount updates.

```json lineNumbers
{
  "id": "8HFTASDATTV",
  "purchase_units": [{
    "reference_id": "d9f80740-38f0-11e8-b467-0ed5f89f718b",
    "amount": {
      "currency_code": "USD",
      "value": "105.00",
      "breakdown": {
        "item_total": {
          "currency_code": "USD",
          "value": "100.00"
        },
        "tax_total": {
          "currency_code": "USD",
          "value": "5.00"
        },
        "shipping": {
          "currency_code": "USD",
          "value": "0.00"
        }
      }
    },
    "shipping_options": [{
      "id": "1",
      "amount": {
        "currency_code": "USD",
        "value": "0.00"
      },
      "type": "SHIPPING",
      "label": "Free Shipping",
      "selected": true
    }, {
      "id": "2",
      "amount": {
        "currency_code": "USD",
        "value": "7.00"
      },
      "type": "SHIPPING",
      "label": "USPS Priority Shipping",
      "selected": false
    }, {
      "id": "3",
      "amount": {
        "currency_code": "USD",
        "value": "10.00"
      },
      "type": "SHIPPING",
      "label": "1-Day Shipping",
      "selected": false
    }]
  }]
}
```

### Merchant success response fields [#merchant-success-response-fields]

A merchant response can include the fields identified in the following table.

| **Field**<br />          | **Description**<br />                                                                                                                                                                       | **Date type** |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------- |
| `id`<br />               | Identifies the merchant. For example, `8HFTASDATTV`.<br />                                                                                                                                  | string        |
| `purchase_units`<br />   | Purchase unit information. Includes `reference_id` and `amount`.<br />                                                                                                                      | object        |
| `reference_id`<br />     | Uniquely identifies the purchase transaction. For example, `d9f80740-38f0-11e8-b467-0ed5f89f718b`.<br />                                                                                    | string        |
| `amount`<br />           | Purchase unit amount in the order. Includes `currency_code`,`value`, and `breakdown`.<br />                                                                                                 | object        |
| `currency_code`<br />    | Code indicating the amount currency type. For example, `USD`.<br />                                                                                                                         | string        |
| `value`<br />            | String denoting the purchase unit amount in the order, formatted as `X.XX`. For example, `105.00`.<br />                                                                                    | amount        |
| `breakdown`<br />        | Amount breakdown. Includes `item_total`, `tax_total,` and `shipping`.<br />                                                                                                                 | object        |
| `item_total`<br />       | Amount item breakdown. Includes `currency_code` and `value`.<br />                                                                                                                          | object        |
| `value`<br />            | Amount item value. For example, `100.0`.<br />                                                                                                                                              | number        |
| `tax_total`<br />        | Amount tax breakdown. Includes `currency_code` and `value`.<br />                                                                                                                           | object        |
| `value`<br />            | String denoting the`tax_total` amount, formatted as `X.XX`. For example, `5.00`.<br />                                                                                                      | number        |
| `shipping`<br />         | Amount shipping breakdown. Includes `currency_code` and `value`.<br />                                                                                                                      | object        |
| `value`<br />            | String denoting the value. amount, formatted as `X.XX`. For example, `0.00`.<br /> In this example, there are no shipping costs associated with the purchase unit.<br />                    | number        |
| `shipping_options`<br /> | Shipping option information. Includes `id`, `amount`, `type`, `label`, and `selected`.<br />                                                                                                | object        |
| `selected`<br />         | Determines which options are selected by default. Possible values are `true` or `false`.                                                                                                    | boolean       |
| `id`<br />               | Shipping option identifier. For example, `1`.<br />                                                                                                                                         | number        |
| `amount`<br />           | Amount for the selected shipping option. For example, `currency_code` and `value`.<br />                                                                                                    | object        |
| `value`<br />            | String denoting the value. amount for the selected shipping option, formatted as `X.XX`. For example, `0.00`. The value depends upon the selected `label`.<br />                            | number        |
| `type`<br />             | An enum that indicates the type of delivery for the selected option. For example, `SHIPPING` or `PICKUP`.<br />                                                                             | string        |
| `label`<br />            | Dropdown menu option selected by the buyer. Indicates the type of `SHIPPING`. For example, `Free Shipping`. <br />Other labels include `USPS Priority Shipping` and `1-Day Shipping`.<br /> | string        |

The order amount automatically updates based on the options selected by buyers unless you are subscribed to the `shipping_options` callback. If you are subscribed to `shipping_options`, ensure the callback response includes the updated total cost so that the checkout page can be updated. You can use the `onShippingOptionsChange()` callback to update your own database with the new cost amount.

### Merchant decline response [#merchant-decline-response]

A merchant can issue a `422` error to decline a callback event. In the response, the merchant should provide a reason why the callback is being declined. The following reasons are supported:

| Callback event type<br /> | Error<br />                | Description<br />                                                                                         |
| ------------------------- | -------------------------- | --------------------------------------------------------------------------------------------------------- |
| Shipping address<br />    | `ADDRESS_ERROR`<br />      | Your order can't be shipped to this address.<br />                                                        |
| Shipping address<br />    | `COUNTRY_ERROR`<br />      | Your order can't be shipped to this country.<br />                                                        |
| Shipping address<br />    | `STATE_ERROR`<br />        | Your order can't be shipped to this state.<br />                                                          |
| Shipping address<br />    | `ZIP_ERROR`<br />          | Your order can't be shipped to this zip.<br />                                                            |
| Shipping option<br />     | `METHOD_UNAVAILABLE`<br /> | The shipping method you selected is unavailable. To continue, choose another way to get your order.<br /> |
| Shipping option<br />     | `STORE_UNAVAILABLE`<br />  | Part of your order isn't available at this store.<br />                                                   |

Here is a sample decline callback from the merchant. In this case, there is an HTTP `422 Unprocessable Entity` response, which is a country error.

```json lineNumbers
{
  "name": "UNPROCESSABLE_ENTITY",
  "details": [{
    "issue": "COUNTRY_ERROR"
  }]
}
```
