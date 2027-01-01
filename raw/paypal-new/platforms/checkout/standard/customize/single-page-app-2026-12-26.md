<!-- Source URL: https://developer.paypal.com/platforms/checkout/standard/customize/single-page-app.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: PayPal Checkout with single-page applications
badges:
  - type: neutral
    text: STANDARD
---

# PayPal Checkout with single-page applications (/platforms/checkout/standard/customize/single-page-app)



Use this guide if your integration uses a single-page application to accept payments, built on a library or framework such as React, Vue, or Angular.

## Know before you code [#know-before-you-code]

> **Info:**
>
> ### PayPal Checkout [#paypal-checkout]
>
> This feature modifies an existing PayPal Checkout integration and uses the following:
>
> * [JavaScript SDK:](/sdk/js/) Adds PayPal-supported payment methods.
> * [Orders REST API:](/api/orders/v2) Create, update, retrieve, authorize, and capture orders.
>
> [PayPal Checkout](/checkout)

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
> ### Explore PayPal APIs with Postman [#explore-paypal-apis-with-postman]
>
> You can use Postman to explore and test PayPal APIs. Learn more in our [Postman guide](/api/rest/postman).

## 1. Add JavaScript SDK [#1-add-javascript-sdk]

The JavaScript SDK shows your payer's available payment methods on your checkout page.

Set up the PayPal Checkout for your application by using the JavaScript SDK and handling the payer's interactions with the PayPal Checkout button. Place the following `script` tag in your `index.html` page based on how you plan to render payment buttons, so the `paypal` object is available when you need it in the checkout flow. You can render the payment buttons either immediately, or after user action, navigation, or other page change:

### Sample request for immediate [#sample-request-for-immediate]

```html lineNumbers
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID">
</script>
```

### Sample request for on change [#sample-request-for-on-change]

```html lineNumbers
<script defer src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID">
</script>
```

> **Info:** Note: This sample code is optimized for JavaScript performance. To learn more about how to optimize the JavaScript SDK, see [JavaScript SDK performance optimization](/sdk/js/performance/).

### Modify the code [#modify-the-code]

Copy the sample request and modify it as follows:

1. Copy the sample JavaScript SDK code and paste it into your checkout page.
2. In the SDK code, replace `YOUR_CLIENT_ID` with your client ID.
3. Pass parameters to replace default values, such as `USD` for `currency`. To learn more about the default values, see the [JavaScript SDK script configuration](/sdk/js/configuration/).

## 2. Add payment buttons driver [#2-add-payment-buttons-driver]

Add payment buttons to your single-page application's library or framework:

#### React sample request

```jsx lineNumbers
const PayPalButton = paypal.Buttons.driver("react", {
    React,
    ReactDOM
});
```

#### Angular sample request

```javascript lineNumbers
paypal.Buttons.driver("angular", window.angular);
```

#### Angular 2 sample request

```javascript lineNumbers
paypal.Buttons.driver("angular2", ng.core);
```

#### Vue

```javascript lineNumbers
paypal.Buttons.driver("vue", window.Vue);
```

## 3. Add payment buttons to app [#3-add-payment-buttons-to-app]

Choose your JavaScript library or framework:

* React.
* Angular
* Angular 2
* Angular 2 using TypeScript
* Vue

### React [#react]

The React samples are separated into a component implementation and a functional implementation.

#### Component implementation

```jsx lineNumbers
import React from "react";
import ReactDOM from "react-dom"
const PayPalButton = paypal.Buttons.driver("react", {
    React,
    ReactDOM
});
class YourComponent extends React.Component {
    createOrder(data) {
        // Order is created on the server and the order id is returned
        return fetch("/my-server/create-paypal-order", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "Authorization": "Bearer ACCESS-TOKEN",
                    "PayPal-Partner-Attribution-Id": "BN-CODE",
                    "PayPal-Auth-Assertion": "AUTH-ASSERTION-JWT",
                },
                // use the "body" param to optionally pass additional order information
                // like product skus and quantities
                body: JSON.stringify({
                    cart: [{
                        sku: "YOUR-PRODUCT-STOCK-KEEPING-UNIT",
                        quantity: "YOUR-PRODUCT-QUANTITY",
                    }, ],
                }),
            })
            .then((response) => response.json())
            .then((order) => order.id);
    }
    onApprove(data) {
        // Order is captured on the server
        return fetch("/my-server/capture-paypal-order", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    orderID: data.orderID
                })
            })
            .then((response) => response.json());
    }
    render() {
        return ( <
            PayPalButton createOrder = {
                (data, actions) => this.createOrder(data)
            }
            onApprove = {
                (data, actions) => this.onApprove(data)
            }
            />
        );
    }
}
```

#### Functional implementation

```javascript lineNumbers
import React from "react";
import ReactDOM from "react-dom"
const PayPalButton = paypal.Buttons.driver("react", {
    React,
    ReactDOM
});

function YourComponent() {
    const createOrder = (data) => {
        // Order is created on the server and the order id is returned
        return fetch("/my-server/create-paypal-order", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "Authorization": "Bearer ACCESS-TOKEN",
                    "PayPal-Partner-Attribution-Id": "BN-CODE",
                    "PayPal-Auth-Assertion": "AUTH-ASSERTION-JWT",
                },
                // use the "body" param to optionally pass additional order information
                // like product skus and quantities
                body: JSON.stringify({
                    cart: [{
                        sku: "YOUR-PRODUCT-STOCK-KEEPING-UNIT",
                        quantity: "YOUR-PRODUCT-QUANTITY",
                    }, ],
                }),
            })
            .then((response) => response.json())
            .then((order) => order.id);
    };
    const onApprove = (data) => {
        // Order is captured on the server and the response is returned to the browser
        return fetch("/my-server/capture-paypal-order", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    orderID: data.orderID
                })
            })
            .then((response) => response.json());
    };
    return ( <
        PayPalButton createOrder = {
            (data) => createOrder(data, actions)
        }
        onApprove = {
            (data) => onApprove(data, actions)
        }
        />
    );
}
```

#### Angular

```javascript lineNumbers
paypal.Buttons.driver("angular", window.angular);
angular
    .module("app", ["paypal-buttons"])
    .controller("appController", function($scope) {
        $scope.opts = {
            createOrder: function(data) {
                // Order is created on the server and the order id is returned
                return fetch("/my-server/create-paypal-order", {
                        method: "POST",
                        headers: {
                            "Content-Type": "application/json",
                            "Authorization": "Bearer ACCESS-TOKEN",
                            "PayPal-Partner-Attribution-Id": "BN-CODE",
                            "PayPal-Auth-Assertion": "AUTH-ASSERTION-JWT",
                        },
                        // use the "body" param to optionally pass additional order information
                        // like product skus and quantities
                        body: JSON.stringify({
                            cart: [{
                                sku: "YOUR-PRODUCT-STOCK-KEEPING-UNIT",
                                quantity: "YOUR-PRODUCT-QUANTITY",
                            }, ],
                        }),
                    })
                    .then((response) => response.json())
                    .then((order) => order.id);
            },
            onApprove: function(data) {
                // Order is captured on the server
                return fetch("/my-server/capture-paypal-order", {
                        method: "POST",
                        headers: {
                            "Content-Type": "application/json",
                        },
                        body: JSON.stringify({
                            orderID: data.orderID
                        })
                    })
                    .then((response) => response.json());
            },
        };
    });

<body ng-app="app" ng-controller="appController">
    <paypal-buttons props="opts"></paypal-buttons>
</body>
```

#### Angular 2

```javascript lineNumbers
(function() {
        const PayPalButton = paypal.Buttons.driver("angular2", ng.core);
        const appComponent = ng.core
            .Component({
                    selector: "my-app",
                    template:
                        <
                        div id = "app" >
                        <
                        paypal - buttons[props] = "{
                    createOrder: createOrder,
                    onApprove: onApprove
                }
                "></paypal-buttons> < /
                div > ,
            })
    .Class({
            constructor: function() {
                this.createOrder = (function(data) {
                    // Order is created on the server and the order id is returned
                    return fetch("/my-server/create-paypal-order", {
                            method: "POST",
                            headers: {
                                       "Content-Type": "application/json",
                                       "PayPal-Partner-Attribution-Id": "BN-CODE",
                                       "Authorization": "Bearer ACCESS-TOKEN",
                                       "PayPal-Auth-Assertion": "AUTH-ASSERTION-JWT",
                            },
                            // use the "body" param to optionally pass additional order information
                            // like product skus and quantities
                            body: JSON.stringify({
                                cart: [{
                                    sku: "YOUR-PRODUCT-STOCK-KEEPING-UNIT",
                                    quantity: "YOUR-PRODUCT-QUANTITY",
                                }, ],
                            }),
                        })
                        .then((response) => response.json())
                        .then((order) => order.id);
                }).bind(this);
                this.onApprove = (function(data, actions) {
                    // Order is captured on the server
                    return fetch("/my-server/capture-paypal-order", {
                            method: "POST",
                            headers: {
                                "Content-Type": "application/json",
                            },
                            body: JSON.stringify({
                                orderID: data.orderID
                            })
                        })
                        .then((response) => response.json());
                }).bind(this);
            });
    }
});
const appModule = ng.core
    .NgModule({
        imports: [ng.platformBrowser.BrowserModule, PayPalButton],
        declarations: [appComponent],
        bootstrap: [appComponent],
    })
    .Class({
        constructor: function() {},
    });
document.addEventListener("DOMContentLoaded", function() {
ng.platformBrowserDynamic
    .platformBrowserDynamic()
    .bootstrapModule(appModule);
});
})();

(function() {
        const PayPalButton = paypal.Buttons.driver("angular2", ng.core);
        const appComponent = ng.core
            .Component({
                    selector: "my-app",
                    template:
                        <
                        div id = "app" >
                        <
                        paypal - buttons[props] = "{
                    createOrder: createOrder,
                    onApprove: onApprove
                }
                "></paypal-buttons> <
                /div>,
            })
    .Class({
            constructor: function() {
                this.createOrder = (function(data) {
                    // Order is created on the server and the order id is returned
                    return fetch("/my-server/create-paypal-order", {
                            method: "POST",
                            headers: {
                                "Content-Type": "application/json",
                            },
                            // use the "body" param to optionally pass additional order information
                            // like product skus and quantities
                            body: JSON.stringify({
                                cart: [{
                                    sku: "YOUR-PRODUCT-STOCK-KEEPING-UNIT",
                                    quantity: "YOUR-PRODUCT-QUANTITY",
                                }, ],
                            }),
                        })
                        .then((response) => response.json())
                        .then((order) => order.id);
                }).bind(this);
                this.onApprove = (function(data) {
                    // Order is captured on the server
                    return fetch("/my-server/capture-paypal-order", {
                            method: "POST",
                            headers: {
                                "Content-Type": "application/json",
                            },
                            body: JSON.stringify({
                                orderID: data.orderID
                            })
                        })
                        .then((response) => response.json());
                }).bind(this);
            });
    }
});
const appModule = ng.core
    .NgModule({
        imports: [ng.platformBrowser.BrowserModule, PayPalButton],
        declarations: [appComponent],
        bootstrap: [appComponent],
    })
    .Class({
        constructor: function() {},
    });
document.addEventListener("DOMContentLoaded", function() {
ng.platformBrowserDynamic
    .platformBrowserDynamic()
    .bootstrapModule(appModule);
});
})();
```

#### Angular 2 using TypeScript

```javascript lineNumbers
@ng.core.Component({
    selector: 'my-app',
    template:
        <
        div id = "app" >
        <
        paypal - buttons[props] = "{
    createOrder: createOrder,
    onApprove: onApprove
}
"></paypal-buttons> <
/div>,
})
class AppComponent {
    createOrder(data) {
        // Order is created on the server and the order id is returned
        return fetch("/my-server/create-paypal-order", {
                method: "POST",
                headers: {
                   "Content-Type": "application/json",
                   "PayPal-Partner-Attribution-Id": "BN-CODE",
                   "Authorization": "Bearer ACCESS-TOKEN",
                   "PayPal-Auth-Assertion": "AUTH-ASSERTION-JWT",
                },
                // use the "body" param to optionally pass additional order information
                // like product skus and quantities
                body: JSON.stringify({
                    cart: [{
                        sku: "YOUR-PRODUCT-STOCK-KEEPING-UNIT",
                        quantity: "YOUR-PRODUCT-QUANTITY",
                    }, ],
                }),
            })
            .then((response) => response.json())
            .then((order) => order.id);
    }
    onApprove(data, actions) {
        // Order is captured on the server
        return fetch("/my-server/capture-paypal-order", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    orderID: data.orderID
                })
            })
            .then((response) => response.json());
    }
}
@ng.core.NgModule({
    imports: [
        ng.platformBrowser.BrowserModule,
        paypal.Buttons.driver('angular2', ng.core)
    ],
    declarations: [
        AppComponent
    ],
    bootstrap: [
        AppComponent
    ]
})
class AppModule {}
ng.platformBrowserDynamic
    .platformBrowserDynamic()
    .bootstrapModule(AppModule);
```

#### Vue

```javascript lineNumbers
<div id="container">
    <app></app>
</div>
<script>
    const PayPalButton = paypal.Buttons.driver('vue', window.Vue)

    Vue.component("app", {
        // The style prop for the PayPal button should be passed in as `style-object` or `styleObject` to avoid conflict with Vue's `style` reserved prop.
        template: `
            <paypal-buttons :on-approve="onApprove" :create-order="createOrder" :on-shipping-address-change="onShippingAddressChange" :on-shipping-options-change="onShippingOptionsChange" :on-error="onError" :style-object="style" />
          `,
        components: {
            "paypal-buttons": PayPalButton,
        },

        computed: {
            createOrder: function() {
                return (data) => {
                    // Order is created on the server and the order id is returned
                    return fetch("/my-server/create-paypal-order", {
                            method: "POST",
                            headers: {
                                "Content-Type": "application/json",
                                "Authorization": "Bearer ACCESS-TOKEN",
                                "PayPal-Partner-Attribution-Id": "BN-CODE",
                                "PayPal-Auth-Assertion": "AUTH-ASSERTION-JWT",
                            },
                            // use the "body" param to optionally pass additional order information
                            // like product skus and quantities
                            body: JSON.stringify({
                                cart: [{
                                    sku: "YOUR-PRODUCT-STOCK-KEEPING-UNIT",
                                    quantity: "YOUR-PRODUCT-QUANTITY",
                                }, ],
                            }),
                        })
                        .then((response) => response.json())
                        .then((order) => order.id);
                }
            },
            onApprove: function() {
                return (data) => {
                    // Order is captured on the server
                    return fetch("/my-server/capture-paypal-order", {
                            method: "POST",
                            headers: {
                                "Content-Type": "application/json",
                            },
                            body: JSON.stringify({
                                orderID: data.orderID
                            })
                        })
                        .then((response) => response.json());
                }
            },
            onShippingAddressChange(data, actions) {
                if (data.shippingAddress.countryCode !== 'US') {
                    return actions.reject(data.errors.COUNTRY_ERROR);
                }
            },
            onShippingOptionsChange(data, actions) {
                if (data.selectedShippingOption.type === 'PICKUP') {
                    return actions.reject(data.errors.STORE_UNAVAILABLE);
                }
            },
            onError: function() {
                return (err) => {
                    console.error(err);
                    window.location.href = "/your-error-page-here";
                }
            },
            style: function() {
                return {
                    shape: 'pill',
                    color: 'gold',
                    layout: 'horizontal',
                    label: 'paypal',
                    tagline: false,
                }
            },
        },
    });

    const vm = new Vue({
        el: "#container",
    });
</script>
```

## Next steps [#next-steps]

> **Info:** Test in sandbox
>
> Test in the PayPal sandbox.

> **Info:** Go live
>
> Move from PayPal's production environment to go live.
