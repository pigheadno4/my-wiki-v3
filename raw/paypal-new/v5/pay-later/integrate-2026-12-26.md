<!-- Source URL: https://developer.paypal.com/v5/pay-later/integrate.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Add Pay Later Messaging with the PayPal JS SDK v5
description: Use the PayPal JS SDK v5 to display Pay Later Messaging on product
  pages, cart pages, and at checkout.
badges:
  - type: neutral
    text: JavaScript SDK v5
---

# Add Pay Later Messaging with the PayPal JS SDK v5 (/v5/pay-later/integrate)



The PayPal Messages SDK lets you display Pay Later Messaging, such as Pay in 4 or Pay Monthly, on your site. With a script tag and a few HTML attributes or JavaScript, you can render customizable financing messages on product pages, cart pages, and at checkout, and update them automatically as cart values change. For more information about Pay Later offers, eligibility, and country availability, see [Pay Later overview](/reports/overview).

When you finish this guide, your site will include Pay Later Messaging.

> **Note:** For a full list of configuration options, see the [Pay Later reference](./reference).

## Before you begin [#before-you-begin]

* [Integrate PayPal Checkout](/v5/checkout/one-time/).
* Get a PayPal Client ID from the [PayPal Developer Dashboard](https://developer.paypal.com/dashboard/). Replace `CLIENT_ID` with your sandbox or production client ID.

## Step-by-step guide [#step-by-step-guide]

The following steps show how to build a complete Pay Later integration. Steps [2](#2-add-message-elements-to-the-page) and [4](#4-optional-use-event-hooks) include variation-specific examples. For those steps, follow the option that matches your approach.

### 1. Add the JavaScript SDK [#1-add-the-javascript-sdk]

Add the JavaScript SDK to the `<head>` of your website. Include `messages` in the `components` parameter.

> **Info:** If you've already added the JavaScript SDK to your website, add `'messages'` to the existing `components` value, such as `components=messages,buttons`.

```html
<script
  src="https://www.sandbox.paypal.com/sdk/js?client-id=CLIENT_ID&components=messages,buttons"
  data-namespace="PayPalSDK">
</script>
```

### 2. Add message elements to the page [#2-add-message-elements-to-the-page]

Add `<div>` elements where you want Pay Later Messaging to appear. The SDK renders a message inside any element that has the `data-pp-message` attribute.

> **Info:** HTML attributes and the JavaScript configuration object can be used independently or combined. If there are conflicting settings between the two, the inline HTML attribute setting takes precedence. For a complete list of available attributes and their values, see the [Pay Later Messaging reference](./reference).

#### HTML

Configure messages entirely through `data-pp-*` HTML attributes on the `<div>` element. The SDK automatically scans for elements with `data-pp-message` and renders them — no additional JavaScript is required.

The formatting options differ by page type. Replace `ENTER_VALUE_HERE` with the product price or cart total.

**Product page**

```html
<div
    data-pp-message
    data-pp-style-layout="text"
    data-pp-style-logo-type="inline"
    data-pp-style-text-color="black"
    data-pp-style-text-size="12"
    data-pp-amount=ENTER_VALUE_HERE
    data-pp-placement=product>
</div>
```

**Cart**

```html
<div
    data-pp-message
    data-pp-style-layout="text"
    data-pp-style-logo-type="inline"
    data-pp-style-text-color="black"
    data-pp-style-text-size="12"
    data-pp-amount=ENTER_VALUE_HERE
    data-pp-placement=cart>
</div>
```

**Checkout**

```html
<div
    data-pp-message
    data-pp-style-layout="text"
    data-pp-style-logo-type="inline"
    data-pp-style-text-color="black"
    data-pp-style-text-size="12"
    data-pp-amount=ENTER_VALUE_HERE
    data-pp-placement=payment>
</div>
```

**Home page**

```html
<div
    data-pp-message
    data-pp-style-color="white-no-border"
    data-pp-style-layout="flex"
    data-pp-style-ratio="8x1"
    data-pp-amount=ENTER_VALUE_HERE
    data-pp-placement=home>
</div>
```

**Category page**

```html
<div
    data-pp-message
    data-pp-style-color="white-no-border"
    data-pp-style-layout="flex"
    data-pp-style-ratio="8x1"
    data-pp-amount=ENTER_VALUE_HERE
    data-pp-placement=category>
</div>
```

#### JavaScript

Configure and render messages entirely through JavaScript using the `paypal.Messages` function. The function takes a configuration object as its only argument and returns a message object. The message object has a `render()` function that accepts a CSS selector string, a single `HTMLElement` reference, or an array of `HTMLElement` references.

First, add a target element to your page:

```html
<div class="pp-message"></div>
```

Then call `paypal.Messages`:

```html
<script>
  paypal
    .Messages({
      amount: 500,
      pageType: "product-details",
      style: {
        layout: "text",
        logo: {
          type: "inline",
        },
      },
    })
    .render('.pp-message');
</script>
```

The configuration object accepted by `Messages` mirrors the HTML attributes on targeted elements. For example, `data-pp-style-layout` corresponds to the configuration object path `style.layout`. For a complete list of configuration properties and their equivalent HTML attributes, see the [Pay Later Messaging reference](./reference).

### 3. (Optional) Handle dynamic amount updates [#3-optional-handle-dynamic-amount-updates]

The SDK attaches observers to all `data-pp-*` attributes on targeted message elements. When you change an attribute — such as updating `data-pp-amount` from `100` to `200` when a customer updates item quantity in their cart — the SDK automatically detects the change and renders a new message if necessary.

Do not call `render()` again when updating attributes on existing message elements. However, if new HTML content is dynamically injected into the document and you want to render a message inside the new HTML, call `render()` again and specify the new targets.

```javascript
// Update data-pp-amount when cart changes; SDK re-renders automatically
messageElement.setAttribute("data-pp-amount", newPrice);
```

### 4. (Optional) Use event hooks [#4-optional-use-event-hooks]

The `messages` component lets you pass in callback functions that are triggered on certain events. Use these to send data to your own analytics platform.

| Event      | Description                                                               |
| ---------- | ------------------------------------------------------------------------- |
| `onRender` | Invoked after each message renders into the DOM                           |
| `onClick`  | Invoked after a user selects the message                                  |
| `onApply`  | Invoked after a user selects the Apply button or link in the pop-up modal |

#### JavaScript callbacks

Add event hooks as properties on the configuration object passed to `paypal.Messages()`:

```html
<head>
    <script src="https://www.paypal.com/sdk/js?client-id=CLIENT_ID&components=messages">
    </script>
</head>
<body>
    <div class="pp-message"></div>
    <script>
        paypal
          .Messages({
            amount: 500,
            pageType: 'product-details',
            style: {
              layout: 'text',
              logo: {
                type: 'primary',
                position: 'top'
              }
            },
            onRender: () => {
              console.log('Callback called on render')
              // Send a render event to your analytics platform
            },
            onClick: () => {
              console.log('Callback called on click')
              // Send a click event to your analytics platform
            },
            onApply: () => {
              console.log('Callback called on apply')
              // Send an apply event to your analytics platform
            }
          })
          .render('.pp-message');
    </script>
</body>
```

#### HTML attributes

Add event hooks using inline HTML attributes:

```html
<div
  data-pp-message
  data-pp-onrender="console.log('Callback called on render')"
  data-pp-onclick="console.log('Callback called on click')"
  data-pp-onapply="console.log('Callback called on apply')"
></div>
```

> **Warning:** Event handlers defined in HTML attributes override duplicate handlers from the JavaScript API.

### 5. (Optional) Render multiple messages [#5-optional-render-multiple-messages]

You can use the JavaScript configuration to declare shared or common settings, while using HTML attributes to customize individual messages. The SDK renders a message into any element with the `data-pp-message` attribute or elements matching the target you defined in the `Messages()` call.

```html
<head>
  <script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=messages"></script>
</head>
<body>
  <ul class="listings">
    <li class="listing">
      <div class="listing__content">
        <div class="listing__title">Product Name 1</div>
        <div class="listing__price">$50</div>
      </div>
      <div class="pp-message">
        <!-- Pay Later message will be inserted here -->
      </div>
    </li>
    <li class="listing">
      <div class="listing__content">
        <div class="listing__title">Product Name 2</div>
        <div class="listing__price">$100</div>
      </div>
      <div class="pp-message">
        <!-- Pay Later message will be inserted here -->
      </div>
    </li>
  </ul>
  <script>
    // Grab all product listings on the page
    const listings = Array.from(document.querySelectorAll(".listing"));

    // Loop through each listing and set data-pp-amount from the product price
    listings.forEach((listing) => {
      const price = Number(
        listing.querySelector(".listing__price").textContent.slice(1)
      );
      const messageElement = listing.querySelector('.pp-message');
      // The SDK monitors message elements for attribute changes
      messageElement.setAttribute("data-pp-amount", price);
    });

    // Render all Pay Later messages with shared style config
    paypal
      .Messages({
        style: {
          layout: "text",
          logo: {
            type: "primary",
            position: "top",
          },
        },
      })
      .render('.pp-message');
  </script>
</body>
```

### 6. (Optional) Integrate into a single page app [#6-optional-integrate-into-a-single-page-app]

The JavaScript SDK should only be loaded once. Add the `<script>` tag in the `<head>` of your main HTML document. Do not reload the SDK on state changes or router updates.

If the state or routes in your single page app change and render new content and messages, call `paypal.Messages.render()` again and specify the new targets.

## Test and go live [#test-and-go-live]

Save your website and publish it to start testing Pay Later Messaging. Confirm that messaging displays on all appropriate pages.

When you've finished testing, you're ready to go live:

1. Change your sandbox `CLIENT_ID` to a production `CLIENT_ID` in the JavaScript SDK and in your HTML.
2. If you created or updated pages on a website, move that code from the test environment to the live environment.

## Troubleshooting [#troubleshooting]

Message components, console warnings, and errors include configuration attributes and object validations. Configuration properties have distinct validation checks for input formatting and values. For a full list of accepted options, see the [Pay Later Messaging reference](./reference).

If validation fails, the developer console in your web browser displays warning messages that tell you which property is invalid and what you should do to resolve the issue. Depending on the message type, the library attempts to fall back to the relevant default values.

## Related content [#related-content]

For a complete list of all configuration options, see the [Pay Later reference](./reference).
