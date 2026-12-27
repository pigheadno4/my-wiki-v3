<!-- Source URL: https://developer.paypal.com/payment-links-buttons/troubleshooting.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Troubleshooting
description: Diagnose and resolve common issues so Payment Links and Buttons
  display properly and provide a smooth checkout experience.
badges:
  - type: neutral
    text: No-code
  - type: neutral
    text: REST API
  - type: neutral
    text: JavaScript SDK v5
---

# Troubleshooting (/payment-links-buttons/troubleshooting)



Use this guide to identify and fix common issues that prevent Payment Links and Buttons from displaying or working as expected.

## Account and availability [#account-and-availability]

Use these solutions when you cannot access Payment Links and Buttons, customers cannot use a payment method, or account restrictions prevent payments.

### Payment Links and Buttons are missing from my account [#payment-links-and-buttons-are-missing-from-my-account]

Payment Links and Buttons are available only for Business accounts. To access this feature, upgrade your existing account or create a new [Business account](https://www.paypal.com/webapps/mpp/account-selection).

### Customer cannot see all payment methods [#customer-cannot-see-all-payment-methods]

Payment method availability depends on the customer's country and eligibility. Not all payment methods appear for every buyer.

### Payment Links and Buttons are not working [#payment-links-and-buttons-are-not-working]

Account restrictions can prevent customers from completing payments. Common symptoms include a generic "something went wrong" message or a `payment_denied` error.

To resolve this:

1. Log in to your PayPal account and check for any notifications or required action items.
2. Contact PayPal support to identify and resolve the specific restriction on your account.

## Button display and integration [#button-display-and-integration]

Use these solutions when a button does not appear on your page or shows an error in the browser console.

### Button does not appear [#button-does-not-appear]

The button might not display if your site cannot load required PayPal resources because of your Content Security Policy (CSP) or connectivity issues.

#### Check basic connectivity [#check-basic-connectivity]

* Load a few other websites to make sure your internet connection works.
* Open other pages on your site and confirm that they load as expected.

#### Confirm the button exists in your PayPal account [#confirm-the-button-exists-in-your-paypal-account]

1. Sign in to your [PayPal Business account](https://www.paypal.com/business/open-business-account?_ga=2.49411041.673139926.1760916697-1259758161.1760473483).
2. In the navigation menu, select **Pay & Get Paid** > **Create Payment Links and Buttons**.
3. Select **More actions > Saved links and buttons**.
4. In the list, find the button, and then select **Open** to expand options.
5. Select **View**, and verify that the button code in the UI matches the code you pasted into your page.\
   If the button still does not appear, check for CSP errors.

#### Check for CSP errors [#check-for-csp-errors]

A CSP can prevent the button from loading PayPal scripts, frames, images, or network calls.

#### Check the browser console for CSP errors [#check-the-browser-console-for-csp-errors]

1. Open your product page where you pasted the button code.
2. Right-click the page, and then select **Inspect**.
3. Select the **Console** tab.
4. Look for CSP errors that mention PayPal domains or the PayPal JavaScript SDK, such as errors that refuse to load `https://www.paypal.com/sdk/js` or frame `https://www.paypal.com/`.
5. If you see these errors, update your CSP to allow the required PayPal domains.

#### Fix CSP defined in HTML [#fix-csp-defined-in-html]

If you set your CSP in a `<meta>` tag in your HTML, replace your current CSP meta tag with this example so your page can load PayPal resources:

```html
<meta http-equiv="Content-Security-Policy" content="default-src 'self';
script-src 'unsafe-inline' https://*.paypal.com https://*.paypalobjects.com;
style-src 'unsafe-inline' https://*.paypal.com;
connect-src https://*.paypal.com;
frame-src https://*.paypal.com;
img-src https://*.paypal.com https://*.paypalobjects.com">
```

This policy allows the JavaScript SDK, frames, images, and network calls, and restricts other sources to your own origin.

#### Fix CSP defined on the server [#fix-csp-defined-on-the-server]

If you configure your CSP in HTTP response headers, update your headers to include PayPal as an allowed source. Use this example as a starting point and merge it into your existing CSP header:

```text
Content-Security-Policy: default-src 'self';
script-src 'unsafe-inline' https://*.paypal.com https://*.paypalobjects.com;
style-src 'unsafe-inline' https://*.paypal.com;
connect-src https://*.paypal.com;
frame-src https://*.paypal.com;
img-src https://*.paypal.com https://*.paypalobjects.com;
```

After you update your CSP:

1. Reload your product page.
2. Open the console again, and confirm that CSP errors related to PayPal no longer appear.
3. Verify that the button now renders correctly.

### Some buttons do not display on my page [#some-buttons-do-not-display-on-my-page]

Conflicting IDs, currencies, or scripts can prevent buttons from rendering.

* Don't reuse the same stacked button ID on a single page. If you paste the same button ID multiple times, only the first button shows up.
* If you add several different button IDs and the page is slow or buttons don't show up, make sure you include the JavaScript SDK script with your client ID only once on the page for each currency. The script should look like this, with your own client ID and currency value:

```html
<script src="https://www.paypal.com/sdk/js?client-id=XYZ&components=hosted-buttons&enable-funding=venmo&currency=USD"></script>
```

## Checkout, locale, and language [#checkout-locale-and-language]

Use these solutions when customers encounter unexpected behavior during checkout.

### Continue Shopping link appears on the payment page [#continue-shopping-link-appears-on-the-payment-page]

To remove the **Continue Shopping** link, remove the Homepage URL from your Payment Link settings.

### Billing address country incorrectly set to US [#billing-address-country-incorrectly-set-to-us]

When a customer selects the credit or debit card option, the billing address country defaults to US regardless of the customer's actual location. This happens because the billing address is determined by the buyer's browser locale settings.

The fix depends on the product you are using:

| Product               | Fix                                                                                                                                                                                                                                                                                                                                          | Notes                                                                                                                                  |
| :-------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------- |
| Payment Links         | Append `locale.x` and `country.x` query parameters to the payment link.URL: `https://www.paypal.com/ncp/payment/YOUR_LINK_ID?locale.x=en_CA&country.x=CA`See [locale](/sdk/js/v5/configuration#locale) for a list of supported locale codes.                                                                                                 | This fix applies to all buyers regardless of locale or country settings. A US buyer accessing this link is also treated as a CA buyer. |
| Buy Buttons           | Append `locale.x` and `country.x` query parameters to the button script.For example, to set the locale to Japan, use `https://www.paypal.com/sdk/js?client-id=XYZ&components=hosted-buttons&locale.x=ja_JP&country.x=JP`.See [locale](/sdk/js/v5/configuration#locale) for a list of supported locale codes.                                 | This fix applies to all buyers regardless of locale or country settings. A US buyer accessing this link is also treated as a JP buyer. |
| Shopping Cart Buttons | Add `locale` and `country` attributes to the button script.For example, to set the locale to Japan, use `<script src="https://www.paypalobjects.com/ncp/sb/cart/cart.js" data-merchant-id="YOUR_HOSTED_BUTTON_ID" locale="ja_JP" country="JP"></script>`.See [locale](/sdk/js/v5/configuration#locale) for a list of supported locale codes. | This fix applies to all buyers regardless of locale or country settings. A US buyer accessing this link is also treated as a JP buyer. |

### Checkout displays the wrong language [#checkout-displays-the-wrong-language]

The `LANG` cookie set during a buyer's previous PayPal.com visit takes priority over their browser locale preference, which can cause the checkout page to display in an unexpected language.

The fix depends on the product you are using:

| Product               | Fix                                                                                                                                                                                                                                                                                                                                          | Notes                                                                                                                                  |
| :-------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------- |
| Payment Links         | Append `locale.x` and `country.x` query parameters to the payment link.URL: `https://www.paypal.com/ncp/payment/YOUR_LINK_ID?locale.x=en_CA&country.x=CA`See [locale](/sdk/js/v5/configuration#locale) for a list of supported locale codes.                                                                                                 | This fix applies to all buyers regardless of locale or country settings. A US buyer accessing this link is also treated as a CA buyer. |
| Buy Buttons           | Append `locale.x` and `country.x` query parameters to the button script.For example, to set the locale to Japan, use `https://www.paypal.com/sdk/js?client-id=XYZ&components=hosted-buttons&locale.x=ja_JP&country.x=JP`.See [locale](/sdk/js/v5/configuration#locale) for a list of supported locale codes.                                 | This fix applies to all buyers regardless of locale or country settings. A US buyer accessing this link is also treated as a JP buyer. |
| Shopping Cart Buttons | Add `locale` and `country` attributes to the button script.For example, to set the locale to Japan, use `<script src="https://www.paypalobjects.com/ncp/sb/cart/cart.js" data-merchant-id="YOUR_HOSTED_BUTTON_ID" locale="ja_JP" country="JP"></script>`.See [locale](/sdk/js/v5/configuration#locale) for a list of supported locale codes. | This fix applies to all buyers regardless of locale or country settings. A US buyer accessing this link is also treated as a JP buyer. |
