<!-- Source URL: https://developer.paypal.com/reference/guidelines/browser-support.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Browser support for JavaScript SDK v5
description: Look up supported browsers, browser features, and known limitations
  for the payment buttons.
badges:
  - type: neutral
    text: JavaScript SDK v5
---

# Browser support for JavaScript SDK v5 (/reference/guidelines/browser-support)



Check the supported browsers and browser features for the JavaScript SDK payment buttons. The payment buttons might continue to work in browsers that are not listed, but compatibility is not guaranteed.

## Supported browsers by platform [#supported-browsers-by-platform]

| Desktop                      | Mobile                                 |
| ---------------------------- | -------------------------------------- |
| Chrome version 41 and later  | Chrome version 41 and later            |
| Firefox version 43 and later | Firefox version 15 and later           |
| Safari version 8 and later   | Safari version 9 and later             |
| Opera version 12 and later   | Samsung Internet Browser 8.2 and later |
| Edge version 14 and later    | Silk Browser 72 and later              |

See additional considerations for [Internet Explorer and Edge](#internet-explorer-and-edge).

## Browser features and polyfills [#browser-features-and-polyfills]

The JavaScript SDK works as a standalone script, with no polyfill requirement. If you use features such as `fetch` or `Promise` in your integration to call your server or run asynchronous tasks, you might need to install a [polyfill](https://developer.mozilla.org/en-US/docs/Glossary/Polyfill) so your app works in older browsers.

## Content security policy rules [#content-security-policy-rules]

The payment buttons render `style` and `script` tags on the page inside the button iframe. Your [Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/CSP) rules might block these tags. To avoid this:

1. Send a nonce for both [script-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy/script-src) and [style-src](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy/style-src) directives:

   `Content-Security-Policy: script-src 'nonce-xyz123'; style-src 'nonce-xyz123';`
2. Pass the nonce to the JavaScript SDK:

   ```html lineNumbers
   <script src="https://www.paypal.com/sdk/js?client-id=test" data-csp-nonce="xyz-123">
   ```

## Web views [#web-views]

* If your site loads in a third-party web view, such as when a buyer views your store after selecting a link in a social media mobile app, the payment buttons continue to work.
* Do not load your own site in a web view. PayPal does not support this integration style.

## Pop-up blockers [#pop-up-blockers]

The checkout opens in a pop-up window. The payment buttons continue to work if pop-up blockers are active. However, PayPal recommends that you do not use pop-up blockers with this integration.

## Internet Explorer and Edge [#internet-explorer-and-edge]

A payment integration does not work correctly in the intranet or trusted modes of Internet Explorer or Edge. These modes prevent the script from interacting with iframes and pop-up windows, which are central components of the JavaScript SDK.

### Determine whether intranet or trusted mode affects your customers [#determine-whether-intranet-or-trusted-mode-affects-your-customers]

Customers who browse an online store in Internet Explorer or Edge normally do not have intranet or trusted mode enabled.

Intranet or trusted mode causes problems only for a customer who meets all of the following conditions:

1. The customer is an employee of a company.
2. The customer browses a domain that the company owns.
3. The customer uses Internet Explorer or Edge.
4. The customer uses a corporate device.
5. The company has a policy that automatically adds the site to intranet or trusted mode.

To test whether intranet mode affects your customers, try the PayPal button on a personal computer or device.

### 1. Check for intranet mode [#1-check-for-intranet-mode]

In Internet Explorer, open your developer tools and check for the following error in the console:

<img src="https://www.paypalobjects.com/ppdevdocs/img/docs/checkout/ie-intranet-1.png" alt="IE,Error,Console" />

Edge does not show this error message, but intranet or trusted mode might still be active.

In both browsers, you might see issues when you select the button or complete a checkout, including unresponsive buttons and error pages.

### 2. Disable intranet and trusted mode [#2-disable-intranet-and-trusted-mode]

Follow these steps to disable intranet and trusted mode:

1. Open the start menu, search for **Internet Options**, and open it.
2. Go to the security panel and be sure **Enable Protected Mode** is disabled. Select **Local intranet**, then select **Sites**: <img src="https://www.paypalobjects.com/ppdevdocs/img/docs/checkout/ie-intranet-3.png" alt="Internet,Explorer,Internet,Options,Security" />
3. Be sure all of the options on this panel are disabled, then select **Advanced**. <img src="https://www.paypalobjects.com/ppdevdocs/img/docs/checkout/ie-intranet-4.png" alt="Internet,Explorer,Internet,Options,Intranet" />
4. Remove any websites from the list: <img src="https://www.paypalobjects.com/ppdevdocs/img/docs/checkout/ie-intranet-5.png" alt="Internet,Explorer,Internet,Options,Intranet,Sites" />
5. Repeat for trusted sites: <img src="https://www.paypalobjects.com/ppdevdocs/img/docs/checkout/ie-intranet-6.png" alt="Internet,Explorer,Internet,Options,Trusted,Sites" />
