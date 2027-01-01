<!-- Source URL: https://developer.paypal.com/sdk/js/v1/reference.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: HostedFields component
---

# HostedFields component (/sdk/js/v1/reference)



> **Important:** **Important:** This documentation covers the legacy JavaScript SDK with the
> `HostedFields` component. For the integration that uses `CardFields`, see the
> current [JavaScript SDK v5 reference](/sdk/js/v5/reference/).

## Overview [#overview]

The JavaScript SDK dynamically exposes objects and methods, based on components you are using. These components are configured in the `components` query string parameter in the URL you have included in the `<script>`.

```html
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=YOUR_COMPONENTS"></script>
```

Allowed components are:

* [`buttons`](#buttons) (default)
* [`marks`](#marks)
* [`hosted-fields`](#hosted-fields)
* [`funding-eligibility`](#funding-eligibility)

## Buttons [#buttons]

The payment buttons automatically render all eligible buttons in a single location on your page.
See the [standard payments](/platforms/checkout/standard/) integration.

```html
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=buttons"></script>
```

### paypal.Buttons(options) [#paypalbuttonsoptions]

* [style](#style)
* [createOrder](#createorder)
* [createSubscription](#createsubscription)
* [onApprove](#onapprove)
* [onCancel](#oncancel)
* [onError](#onerror)
* [onInit/onClick](#oninitonclick)
* [onShippingChange](#onshippingchange)

### `style` [#style]

Customize your buttons by passing in the `style` option.

```javascript
paypal
  .Buttons({
    style: {
      layout: "vertical",
      color: "blue",
      shape: "rect",
      label: "paypal",
    },
  })
  .render("#paypal-button-container");
```

#### Layout [#layout]

Set the `style.layout` option to determine the button layout when multiple buttons are available:

| Value        | Description                                                                                                                                                                                                                          | Layout                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `vertical`   | **Default**. Buttons are stacked vertically with a maximum of six buttons. Recommended when: Presenting a dynamic list of payment options on checkout and shopping cart pages.Leveraging Checkout as a full stack payments platform. | <img src="https://www.paypalobjects.com/ppdevdocs/v1/img/icon-mobile.svg" /> Mobile <br /> <img src="https://www.paypalobjects.com/ppdevdocs/v1/img/docs/pay-later/vertical_mobile.png" width="250" height="210" /><br /> Venmo is available on mobile in U.S. markets only.<hr /><img src="https://www.paypalobjects.com/ppdevdocs/v1/img/icon-web.svg" />Web<br /><img src="https://www.paypalobjects.com/ppdevdocs/v1/img/docs/checkout/vertical_web.png" width="250" />                                                                                                                                                                                                  |
| `horizontal` | Buttons are stacked horizontally with a maximum of two buttons. Recommended when: Placing buttons on a product page, next to the product.Space on the page is limited.Alternative payment options are already provided.              | <img src="https://www.paypalobjects.com/ppdevdocs/v1/img/icon-mobile.svg" /> Mobile <br /> <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.size=medium&funding.allowed=venmo&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect&style.label=paypal" width="250" height="70" frameBorder="0" /><br /> Venmo is available on mobile in U.S. markets only.<hr /><img src="https://www.paypalobjects.com/ppdevdocs/v1/img/icon-web.svg" />Web<br /><img src="https://www.paypalobjects.com/ppdevdocs/v1/img/docs/pay-later/horizontal_web.png" width="250" style="{paddingTop: 0}" /><br /> |

#### Which buttons will I see? [#which-buttons-will-i-see]

The buttons that display are decided automatically, based on a range of factors, including:

* Buyer country
* Device type
* Funding sources the buyer has opted to see

As a result, each buyer might see a unique combination of buttons. Pay Later offers differ by country and have different buttons. To prevent certain buttons from displaying, see [Disable funding](/sdk/js/configuration/#disable-funding) in the JavaScript SDK reference.

#### Color [#color]

Set the `style.color` option to one of these values:

| Value                    | Description                                                                                                                                                                                                                                                                 | Button                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `gold`                   | **Recommended**<br />People around the world know us for the color gold and research confirms it. Extensive testing determined just the right shade and shape that help increase conversion. Use it on your website to leverage PayPal’s recognition and preference.        | <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.color=gold&style.size=medium&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect&style.label=paypal" width="250" height="70" frameBorder="0" />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `blue`                   | **First alternative**<br />If gold doesn't work for your site, try the PayPal `blue` button. Research shows that people know it is our brand color, which provides a halo of trust and security to your experience.                                                         | <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.color=blue&style.size=medium&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect&style.label=paypal" width="250" height="70" frameBorder="0" />                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `silver` `white` `black` | **Second alternatives** <br />If gold or blue doesn't work for your site design or aesthetic, try the `silver`, `white`, or `black` buttons. Because these colors are less capable of drawing people’s attention, we recommend these button colors as a second alternative. | <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.color=silver&style.size=medium&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect&style.label=paypal" width="250" height="70" frameBorder="0" /> <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.color=white&style.size=medium&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect&style.label=paypal" width="250" height="70" frameBorder="0" /> <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.color=black&style.size=medium&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect&style.label=paypal" width="250" height="70" frameBorder="0" /> |

#### Shape [#shape]

Set the `style.shape` option to one of these values:

| Value  | Description                                    | Button                                                                                                                                                                                                                                                                              |
| ------ | ---------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `rect` | **Recommended**<br />The default button shape. | <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.color=gold&style.shape=rect&style.size=medium&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.label=paypal" width="250" height="70" frameBorder="0" /> |
| `pill` | A secondary button shape option.               | <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.color=gold&style.shape=pill&style.size=medium&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.label=paypal" width="250" height="70" frameBorder="0" /> |

#### Size [#size]

By default, the button adapts to the size of its container element.

* To customize the button height, set the `style.height` option to a value from `25` to `55`.
* Your button container element must be wide enough for your horizontal payment buttons.

#### Width [#width]

The button has a default max width of 750px, but you can make the button larger.
Set `style.disableMaxWidth` to `true`. Then, change the max-width value at the container level.

```html
<div id="paypal-button-container" style="max-width:1000px;"></div>

<script>
  paypal
    .Buttons({
      style: {
        disableMaxWidth: true,
      },
    })
    .render("#paypal-button-container");
</script>
```

#### Label [#label]

Set the `style.label` option to one of these values:

| Value         | Description                                                                                                                                                                                                                                                                                                                                | Button                                                                                                                                                                                                                                                                                            |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `paypal`      | **Recommended**<br />The default option. Displays the PayPal logo.                                                                                                                                                                                                                                                                         | <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.color=gold&style.size=medium&style.label=paypal&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect" width="250" height="70" frameBorder="0" />               |
| `checkout`    | Displays the Checkout button.                                                                                                                                                                                                                                                                                                              | <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.color=gold&style.size=medium&style.label=checkout&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect" width="250" height="70" frameBorder="0" />             |
| `buynow`      | Displays the PayPal Buy Now button and initializes the checkout flow.                                                                                                                                                                                                                                                                      | <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.size=medium&style.label=buynow&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect&style.branding=true" width="250" height="70" frameBorder="0" />            |
| `pay`         | Displays the Pay With PayPal button and initializes the checkout flow.                                                                                                                                                                                                                                                                     | <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.size=medium&style.label=pay&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect" width="250" height="70" frameBorder="0" />                                   |
| `installment` | Displays the PayPal installment button and offers a specified number of payments during a payment installment period. Note: The `installment` feature is available only in `MX` and `BR`.Set `style.period` to set the number of payments during the installment period:`BR`: 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12`en_MX`, `MX`: 3, 6, 9, 12 | <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.size=medium&style.label=installment&sessionID=46171950e0&locale.x=en_MX&style.installmentperiod=3&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect" width="250" height="70" frameBorder="0" /> |

#### Tagline [#tagline]

Set the `style.tagline` to `false` to disable the tagline text:

> **Note:** Set the 
>
> `style.layout`
>
>  to 
>
> `horizontal`
>
>  for taglines.

| Value   | Description                                               | Button                                                                                                                                                                                                                                                                                                    |
| ------- | --------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `true`  | **Recommended**<br />Display tagline text <br /> Default. | <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.size=medium&style.label=paypal&style.tagline=true&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect&style.label=paypal" width="250" height="70" frameBorder="0" />  |
| `false` | Disable tagline text.                                     | <iframe src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.size=medium&style.label=paypal&style.tagline=false&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect&style.label=paypal" width="250" height="70" frameBorder="0" /> |

### `createOrder` [#createorder]

The `createOrder` parameter sets up the details of the transaction. This parameter is called when the buyer clicks the PayPal button, which launches the PayPal Checkout window where the buyer logs in and approves the transaction on the paypal.com website.

#### Actions [#actions]

* `order` - Exposes the [create](/docs/api/orders/v2/orders-create) action for creating the order.
* `payment` - **Deprecated**. Migrate to `order` and [upgrade your integration](/platforms/checkout/standard/upgrade-integration/) if using `checkout.js`.

#### Frontend (HTML)

```html lineNumbers
<!DOCTYPE html>
<html>
  <head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
  </head>
  <body>
    <!-- Replace "test" with your own sandbox Business account app client ID -->
    <script src="https://www.paypal.com/sdk/js?client-id=test&currency=USD"></script>
    <!-- Set up a container element for the button -->
    <div id="paypal-button-container"></div>
    <script>
      paypal.Buttons({
        createOrder() {
          return fetch("/my-server/create-paypal-order", {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
            },
            body: JSON.stringify({
              cart: [
                {
                  sku: "YOUR_PRODUCT_STOCK_KEEPING_UNIT",
                  quantity: "YOUR_PRODUCT_QUANTITY",
                },
              ]
            })
          })
          .then((response) => response.json())
          .then((order) => order.id);
        }
      }).render('#paypal-button-container');
    </script>
  </body>
</html>
```

#### Backend (Node.js example)

```javascript lineNumbers
app.post("/my-server/create-paypal-order", async (req, res) => {
  const order = await createOrder();
  res.json(order);
});

// use the orders api to create an order
function createOrder() {
  // create accessToken using your clientID and clientSecret
  // for the full stack example, please see the Standard Integration guide
  // https://developer.paypal.com/docs/multiparty/checkout/standard/integrate/
  const accessToken = "REPLACE_WITH_YOUR_ACCESS_TOKEN";
  return fetch("https://api-m.sandbox.paypal.com/v2/checkout/orders", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${accessToken}`,
    },
    body: JSON.stringify({
      purchase_units: [
        {
          amount: {
            currency_code: "USD",
            value: "100.00",
          },
          reference_id: "d9f80740-38f0-11e8-b467-0ed5f89f718b",
        },
      ],
      intent: "CAPTURE",
      payment_source: {
        paypal: {
          experience_context: {
            payment_method_preference: "IMMEDIATE_PAYMENT_REQUIRED",
            payment_method_selected: "PAYPAL",
            brand_name: "EXAMPLE INC",
            locale: "en-US",
            landing_page: "LOGIN",
            shipping_preference: "SET_PROVIDED_ADDRESS",
            user_action: "PAY_NOW",
            return_url: "https://example.com/returnUrl",
            cancel_url: "https://example.com/cancelUrl",
          },
        },
      },
    }),
  }).then((response) => response.json());
}
```

[Orders v2 API options](/docs/api/orders/v2/orders-create):

* `intent` — The intent to either capture the payment immediately or authorize a payment for an order after order creation. The values are:
  * `CAPTURE` — **Default**. The merchant intends to capture payment immediately after the customer makes a payment.
  * `AUTHORIZE` — The merchant intends to authorize a payment and place funds on hold after the customer makes a payment. Authorized payments are guaranteed for up to three days but are available to capture for up to 29 days. After the three-day honor period, the original authorized payment expires and you must re-authorize the payment. You must make a separate request to capture payments on demand. This intent is not supported when you have more than one `purchase_unit` within your order.

    See [authorize a payment and capture funds later](/docs/checkout/standard/customize/authorization/).

* `purchase_units` — **Required**. An array of purchase units. Each purchase unit establishes a contract between a payer and the payee. Each purchase unit represents either a full or partial order that the payer intends to purchase from the payee. See [purchase unit request object definition](/docs/api/orders/v2/#definition-model-update_purchase_unit_request) for additional information.

* `payment_source` — Optionally define the `payment_source` when creating the order. This can be paypal, a vault token, card information for PCI compliant merchants, or APMs. For more information, see [Orders v2 API](/docs/api/orders/v2/orders-create).

### `createSubscription` [#createsubscription]

Provides a simplified and secure subscription experience. PayPal presents payment types to your buyers automatically, making it easier for them to complete their purchase using methods like Pay with Venmo, PayPal Credit, and credit card payments without reintegration as they are made available.

Pass `vault=true` and `intent=subscription` in the JavaScript SDK to set up a subscription, rather than a one-time transaction.

```html
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=buttons&vault=true&intent=subscription"></script>
```

Finally, implement the `createSubscription` function that's called when the buyer clicks the PayPal button.

#### Actions [#actions-1]

* `create` — Creates a subscription for your plan and includes the plan ID, subscriber details, shipping, and other details. The `plan_id` must belong to the `client-id` configured on the script.

`actions.subscription.create` options:
See the [create subscription](/docs/api/subscriptions/v1/subscriptions-create) endpoint for allowed options defined in the request body. Also see [create a payment button for the subscription](/subscriptions/integrate/v5#3-create-payment-button) for more examples.

```javascript
paypal
  .Buttons({
    createSubscription(data, actions) {
      return actions.subscription.create({
        plan_id: "P-2UF78835G6983425GLSM44MA",
      });
    },

    onApprove(data) {
      alert(
        "You have successfully created subscription " + data.subscriptionID,
      );
    },
  })
  .render("#paypal-button-container");
```

* `revise` — Updates the subscription which could be in `ACTIVE` or `SUSPENDED` status. See [upgrade or downgrade a subscription](/docs/subscriptions/customize/revise-subscriptions/) to use the Subscriptions API to make a revision.

```javascript
paypal
  .Buttons({
    createSubscription(data, actions) {
      // updatedSubscription, status, and subscriptionId are defined by your code
      if (
        updatedSubscription &&
        (status === "ACTIVE" || status === "SUSPENDED")
      ) {
        // if subscription exists, revise it by chaning the plan id
        return actions.subscription.revise(subscriptionId, {
          plan_id: "NEW_SUBSCRIPTION_PLAN_ID",
        });
      } else {
        return actions.subscription.create({
          plan_id: "P-2UF78835G6983425GLSM44MA",
        });
      }
    },

    onApprove(data) {
      alert(
        "You have successfully created subscription " + data.subscriptionID,
      );
    },
  })
  .render("#paypal-button-container");
```

### `onApprove` [#onapprove]

Captures the funds from the transaction and shows a message to the buyer to let them know the transaction is successful. The method is called after the buyer approves the transaction on `paypal.com`.

#### Actions [#actions-2]

`capture()` - Promise returning the [order details](/api/orders/v2/orders-get).

```javascript
paypal
  .Buttons({
    createOrder() {
      // This function sets up the details of the transaction, including the amount and line item details.
      return fetch("/my-server/create-paypal-order", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          cart: [
            {
              sku: "YOUR_PRODUCT_STOCK_KEEPING_UNIT",
              quantity: "YOUR_PRODUCT_QUANTITY",
            },
          ],
        }),
      });
    },
    onApprove(data) {
      // This function captures the funds from the transaction.
      return fetch("/my-server/capture-paypal-order", {
        method: "POST",
        body: JSON.stringify({
          orderID: data.orderID,
        }),
      })
        .then((response) => response.json())
        .then((details) => {
          // This function shows a transaction success message to your buyer.
          alert("Transaction completed by " + details.payer.name.given_name);
        });
    },
  })
  .render("#paypal-button-container");
//This function displays payment buttons on your web page.
```

For the list of order details you receive from `/my-server/capture-paypal-order`, see [capture payment for order](/docs/api/orders/v2/orders-capture) in the Orders API reference.

### `onCancel` [#oncancel]

When a buyer cancels a payment, they typically return to the parent page. You can instead use the `onCancel` function to show a cancellation page or return to the shopping cart.

#### Data attributes [#data-attributes]

`orderId` — ID of the order.

```javascript
paypal
  .Buttons({
    onCancel(data) {
      // Show a cancel page, or return to cart
    },
  })
  .render("#paypal-button-container");
```

### `onError` [#onerror]

If an error prevents buyer checkout, alert the user that an error has occurred with the buttons using the `onError` callback:

```javascript
paypal
  .Buttons({
    onError(err) {
      // For example, redirect to a specific error page
      window.location.href = "/your-error-page-here";
    },
  })
  .render("#paypal-button-container");
```

> **Note:** This error handler is a catch-all. Errors at this point are not expected to be
> handled beyond showing a generic error message or page.

### `onInit`/`onClick` [#oninitonclick]

Called when the button first renders. You can use it for validations on your page if you are unable to do so prior to rendering. For example, enable buttons when form validation passes or disable if it fails.

#### Data attributes [#data-attributes-1]

`fundingSource` — the funding source of the button that was clicked. See the funding sources in the [standalone buttons](/platforms/checkout/standard/customize/standalone-buttons) guide.

```html
<p id="error" class="hidden">Click the checkbox</p>
<label
  ><input id="check" type="checkbox" required /> Click here to continue</label
>

<script>
  paypal
    .Buttons({
      // onInit is called when the button first renders
      onInit(data, actions) {
        // Disable the buttons
        actions.disable();

        // Listen for changes to the checkbox
        document
          .querySelector("#check")
          .addEventListener("change", function (event) {
            // Enable or disable the button when it is checked or unchecked
            if (event.target.checked) {
              actions.enable();
            } else {
              actions.disable();
            }
          });
      },

      // onClick is called when the button is clicked
      onClick() {
        // Show a validation error if the checkbox is not checked
        if (!document.querySelector("#check").checked) {
          document.querySelector("#error").classList.remove("hidden");
        }
      },
    })
    .render("#paypal-button-container");
</script>
```

For cases when you need asynchronous validation, see [asynchronous validation](/docs/checkout/standard/customize/validate-user-input/).

### `paypal.Buttons().isEligible` [#paypalbuttonsiseligible]

Commonly used for [standalone buttons](/platforms/checkout/standard/customize/standalone-buttons/) when you need to check if the funding source is eligible.

```javascript
// Loop over each funding source / payment method
paypal.getFundingSources().forEach(function (fundingSource) {
  // Initialize the buttons
  var button = paypal.Buttons({
    fundingSource: fundingSource,
  });

  // Check if the button is eligible
  if (button.isEligible()) {
    // Render the standalone button for that funding source
    button.render("#paypal-button-container");
  }
});
```

### `paypal.Buttons().render( container )` [#paypalbuttonsrender-container-]

Renders the buttons in the defined container selector.

```javascript
paypal.Buttons().render("#paypal-buttons-container");
```

### `onShippingChange` [#onshippingchange]

While the buyer is on the PayPal site, you can update their shopping cart to reflect the shipping address they chose on PayPal. You can use the callback to:

* Validate that you support the shipping address.
* Update shipping costs.
* Change the line items in the cart.
* Inform the buyer that you do not support their shipping address.

> **Note:** **Availability:** The `onShippingChange` function is not compatible with
> Subscriptions.

#### Data attributes [#data-attributes-2]

`data`: An object containing the buyer’s shipping address. Consists of the following fields:

* `orderID` (required): An ID that represents an order.
* `paymentID` (optional): An ID that represents a payment.
* `paymentToken` (required): An ID/token that represents the resource.
* `shipping_address` (required): The buyer's selected city, state, country, and postal code.
  * `city`: Shipping address city.
  * `state`: Shipping address state or province.
  * `country_code`: Shipping address country.
  * `postal_code`: Shipping address ZIP code or postal code.
* `selected_shipping_option` (optional): Shipping option selected by the buyer.
  * `label`: Custom shipping method label.
  * `type`: Shipping method type (`SHIPPING` or `PICKUP`).
  * `amount`: Additional cost for this method.
    * `currency_code`: ISO currency code (for example, `USD`).
    * `value`: String-formatted decimal format (for example, `1.00`).

#### Actions [#actions-3]

`actions`: An object containing methods to update the contents of the buyer’s cart and interact with PayPal Checkout. Consists of the following methods:

* `resolve`: Indicates to PayPal that you do not need to make any changes to the buyer’s cart.
* `reject`: Indicates to PayPal that you will not support the shipping address provided by the buyer.
* `order`: Client-side order API method.
  * `PATCH`: To make the update, pass an array of change operations in the request, as described in the [order update](/docs/api/orders/v2/orders-patch) API reference. The response returns a promise.

#### Examples [#examples]

1. This example shows not supporting international transactions:

   ```js
   paypal
     .Buttons({
       onShippingChange(data, actions) {
         if (data.shipping_address.country_code !== "US") {
           return actions.reject();
         }

         return actions.resolve();
       },
     })
     .render("#paypal-button-container");
   ```

2. This example shows a more complex situation in which a state has free shipping, but flat-rate shipping is the standard for the rest of the US:

   ```js
   paypal
     .Buttons({
       onShippingChange(data, actions) {
         // Reject non-US addresses
         if (data.shipping_address.country_code !== "US") {
           return actions.reject();
         }

         // Patch the shipping amount
         return fetch("/my-server/patch-paypal-order", {
           method: "PATCH",
           body: JSON.stringify({
             shippingAddress: data.shipping_address,
           }),
         }).then((response) => response.json());
       },
     })
     .render("#paypal-button-container");
   ```

## Marks [#marks]

Use marks when the PayPal buttons are presented alongside other funding sources on the page and the PayPal buttons are shown when the buyer clicks a radio button. See [Display other payment methods](/docs/checkout/standard/customize/display-payment-methods/).

```html
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=buttons,marks"></script>
```

### paypal.Marks(options) [#paypalmarksoptions]

* [`paypal.Marks().isEligible`](#paypalmarksiseligible)
* [`paypal.Marks().render( container )`](#paypalmarksrender-container-)

#### `paypal.Marks().isEligible` [#paypalmarksiseligible]

```html
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=buttons,funding-eligibility,marks"></script>
```

Commonly used for [standalone buttons](/platforms/checkout/standard/customize/standalone-buttons) when you need to check if the funding source is eligible.

```javascript
// Loop over each funding source / payment method
paypal.getFundingSources().forEach(function (fundingSource) {
  // Initialize the marks
  var mark = paypal.Marks({
    fundingSource: fundingSource,
  });

  // Check if the mark is eligible
  if (mark.isEligible()) {
    // Render the standalone mark for that funding source
    mark.render("#paypal-mark-container");
  }
});
```

#### `paypal.Marks().render( container )` [#paypalmarksrender-container-]

Renders the radio buttons that are passed in container selector.

```javascript
paypal.Marks().render("#paypal-marks-container");
```

```html
<!-- Render the radio buttons and marks -->
<label>
  <input type="radio" name="payment-option" value="paypal" checked />
  <div id="paypal-marks-container"></div>
</label>

<label>
  <input type="radio" name="payment-option" value="alternate" />
</label>

<div id="paypal-buttons-container"></div>
<div id="alternate-button-container">
  <button>Pay with a different method</button>
</div>

<script>
  // Render the PayPal marks
  paypal.Marks().render("#paypal-marks-container");

  // Render the PayPal buttons
  paypal.Buttons().render("#paypal-buttons-container");

  // Listen for changes to the radio buttons
  document
    .querySelectorAll("input[name=payment-option]")
    .forEach(function (el) {
      el.addEventListener("change", function (event) {
        // If PayPal is selected, show the PayPal button
        if (event.target.value === "paypal") {
          document.body.querySelector(
            "#alternate-button-container",
          ).style.display = "none";
          document.body.querySelector(
            "#paypal-buttons-container",
          ).style.display = "block";
        }

        // If alternate funding is selected, show a different button
        if (event.target.value === "alternate") {
          document.body.querySelector(
            "#alternate-button-container",
          ).style.display = "block";
          document.body.querySelector(
            "#paypal-buttons-container",
          ).style.display = "none";
        }
      });
    });

  // Hide non-PayPal button by default
  document.body.querySelector("#alternate-button-container").style.display =
    "none";
</script>
```

## Hosted fields [#hosted-fields]

Use when you want to host your own card fields. See [Advanced Credit and Debit Card Payments](/platforms/checkout/advanced/sdk/v1/) for integration guidance.

```html
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=buttons,hosted-fields,funding-eligibility"></script>
```

### paypal.HostedFields [#paypalhostedfields]

* [`paypal.HostedFields.isEligible`](#paypalhostedfieldsiseligible)
* [`paypal.HostedFields().render( options )`](#paypalhostedfieldsrender-options-)

#### `paypal.HostedFields.isEligible` [#paypalhostedfieldsiseligible]

Renders the card fields if there are eligible funding sources.

```javascript
paypal.HostedFields.isEligible();
```

#### `paypal.HostedFields().render( options )` [#paypalhostedfieldsrender-options-]

Renders the card fields in the provided container selector with the specified options.

#### Options [#options]

* `createOrder` (required) — Sets up the details of the order. See [`createOrder`](#createorder).

* `onApprove` (required) — Approves the order. See [`onApprove`](#onapprove).

* `fields` (required)

  | Name              | Description                                                                                                                                                                                                           |
  | ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
  | `number`          | A field for card number. &#x2A;*Required.**                                                                                                                                                                           |
  | `expirationDate`  | A field for expiration date in `MM/YYYY` or `MM/YY` format. This should not be used with the `expirationMonth` and `expirationYear` properties. &#x2A;*Required.**                                                    |
  | `expirationMonth` | A field for expiration month in `MM` format. Use with the `expirationYear` property.                                                                                                                                  |
  | `expirationYear`  | A field for expiration year in `YYYY` or `YY` format. Use with the `expirationMonth` property.                                                                                                                        |
  | `cvv`             | A field for 3- or 4-digit card verification code (like CVV or CID). If you'd like to create a CVV-only payment method nonce to verify a card already stored in your vault, omit all other fields to collect CVV only. |
  | `postalCode`      | A field for postal or region code.                                                                                                                                                                                    |

* `styles` (optional)

  An object that represents CSS that is applied in each hosted field. This object looks similar to CSS. Typically, these styles involve fonts such as `font-family` or `color`.

  You can also pass the name of a class on your site that contains the styles you'd like to apply. The style properties are automatically pulled off the class and applied to the card fields inputs. This is recommended for input elements only. If using a select for the expiration date, unexpected styling can occur.

  Here are the CSS properties that the card fields support. Specify any other CSS on your page and outside of any PayPal configuration. Unsupported properties will fail and put a warning in the console.

  * `appearance`
  * `color`
  * `direction`
  * `font-family`
  * `font-size-adjust`
  * `font-size`
  * `font-stretch`
  * `font-style`
  * `font-variant-alternates`
  * `font-variant-caps`
  * `font-variant-east-asian`
  * `font-variant-ligatures`
  * `font-variant-numeric`
  * `font-variant`
  * `font-weight`
  * `font`
  * `letter-spacing`
  * `line-height`
  * `opacity`
  * `outline`
  * `margin`
  * `padding`
  * `text-shadow`
  * `transition`
  * `-moz-appearance`
  * `-moz-osx-font-smoothing`
  * `-moz-tap-highlight-color`
  * `-moz-transition`
  * `-webkit-appearance`
  * `-webkit-font-smoothing`
  * `-webkit-tap-highlight-color`
  * `-webkit-transition`

  Sample code:

  ```javascript
  paypal.HostedFields.render({
    styles: {
      input: {
        "font-size": "16pt",
        color: "#3A3A3A",
      },
      ".number": {
        "font-family": "monospace",
      },
      ".valid": {
        color: "green",
      },
    },
    fields: {
      number: {
        selector: "#card-number",
      },
      cvv: {
        selector: "#cvv",
        placeholder: "•••",
      },
      expirationDate: {
        selector: "#expiration-date",
      },
    },
  });
  ```

## Funding eligibility [#funding-eligibility]

By default, the payment buttons automatically render all eligible buttons in a single location on your page.

If your use-case permits, you can render individual, standalone buttons for each supported payment method. For example, render the PayPal, Venmo, PayPal Credit, and alternative payment method buttons on different parts of the checkout page, alongside different radio buttons, or on entirely different pages.

Even with standalone buttons, your integrations take advantage of the eligibility logic the JavaScript SDK provides, meaning only the appropriate buttons for the current buyer automatically display.

* [`paypal.rememberFunding( fundingSources )`](#paypalrememberfunding-fundingsources-)
* [`paypal.getFundingSources`](#paypalgetfundingsources)
* [`paypal.isFundingEligible( fundingSource )`](#paypalisfundingeligible-fundingsource-)

```html
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=funding-eligibility"></script>
```

### `paypal.rememberFunding( fundingSources )` [#paypalrememberfunding-fundingsources-]

If a prior funding source was chosen to be remembered by the customer, it is stored for retrieval for future transactions.

```javascript
paypal.rememberFunding([paypal.FUNDING.VENMO]);
```

### `paypal.getFundingSources` [#paypalgetfundingsources]

Loop over funding sources and payment methods.

```javascript
paypal.getFundingSources().forEach(function (fundingSource) {
  // ...
});
```

### `paypal.isFundingEligible( fundingSource )` [#paypalisfundingeligible-fundingsource-]

Check for funding eligibility from current funding sources.

```javascript
paypal.isFundingEligible(fundingSource);
```

## Funding [#funding]

This table includes the available funding sources. By default, the payment buttons automatically render all eligible buttons in a single location on your page. If you need to override this, you can specify the buttons you'd like to show by following the [Standalone payment buttons](/platforms/checkout/standard/customize/standalone-buttons/) guide.

| Funding source               | Payment button               |
| ---------------------------- | ---------------------------- |
| `paypal.FUNDING.PAYPAL`      | PayPal                       |
| `paypal.FUNDING.CARD`        | Credit or debit cards        |
| `paypal.FUNDING.CREDIT`      | PayPal Credit                |
| `paypal.FUNDING.VENMO`       | Venmo                        |
| `paypal.FUNDING.SEPA`        | SEPA-Lastschrift             |
| `paypal.FUNDING.BANCONTACT`  | Bancontact                   |
| `paypal.FUNDING.EPS`         | eps                          |
| `paypal.FUNDING.GIROPAY`     | giropay (Legacy) &#x2A;*\*** |
| `paypal.FUNDING.IDEAL`       | iDEAL                        |
| `paypal.FUNDING.MERCADOPAGO` | Mercado Pago                 |
| `paypal.FUNDING.MYBANK`      | MyBank                       |
| `paypal.FUNDING.P24`         | Przelewy24                   |
| `paypal.FUNDING.SOFORT`      | Sofort (Legacy) &#x2A;*\***  |

> **Important:** **Important:** giropay was sunset on June 30, 2024. PayPal will not support giropay payments starting July 1, 2024. Offer your users PayPal wallet and other alternative payment methods. [Learn more](https://www.paypal.com/cshelp/article/giropay-deprecation-help1183).

> **Important:** **Important:** Sofort was sunset on April 18, 2024. PayPal will not support Sofort payments starting April 19, 2024. Offer your users PayPal wallet and other alternative payment methods. [Learn more](https://www.paypal.com/cshelp/article/sofort-deprecation-help1145).

## Messages [#messages]

Use when you want to display Pay Later messages on your site. Because Pay Later offers differ by country, certain options for the `messages` component render differently depending on country. For complete details, as well as country-specific examples, see Pay Later [Reference](/pay-later/reference).

## See also [#see-also]

* [JavaScript SDK script configuration](/sdk/js/configuration/).
* [Optimize the performance of the JavaScript SDK](/sdk/js/performance/).
