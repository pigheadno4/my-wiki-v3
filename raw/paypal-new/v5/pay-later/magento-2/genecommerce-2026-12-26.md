<!-- Source URL: https://developer.paypal.com/v5/pay-later/magento-2/genecommerce.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Enable Pay Later Messaging on Gene Commerce for Magento (Braintree)
---

# Enable Pay Later Messaging on Gene Commerce for Magento (Braintree) (/v5/pay-later/magento-2/genecommerce)



Promote PayPal Pay Later offers using messaging and buttons on your Magento store using the Gene Commerce plugin.

PayPal offers short-term, interest-free payments and other special financing options that buyers can use to buy now and pay later. You get paid upfront at no additional cost unless you are in the US.

Pay Later Messaging include the following Pay Later offers which are available to US customers only:

* Pay in 4 - Eligible US buyers can pay in four interest-free payments for purchases of $30 to $1,500.

* Pay Monthly - Eligible US buyers can pay in 6, 12, or 24 monthly installments for purchases of $199 to $10,000.

## Know before you begin [#know-before-you-begin]

* Before you begin, learn more about [Pay Later offers](/pay-later/overview).

* The Gene Commerce for Magento plugin can only be used with Braintree. Before you enable Pay Later messaging, download the plugin from the [Magento Marketplace](https://marketplace.magento.com/paypal-module-braintree.html).

* US-based consumers are eligible for Pay Later offers across most of our integrations. As a merchant, you're eligible to promote Pay Later offers if you are based in the US with a US-facing website and a one-time payment integration. Promoting Pay Later offers is not available if you're using vaulted payments or subscriptions.

## How it works [#how-it-works]

These are sample checkout pages with Pay Later Messaging and button enabled for webpages and mobile devices.

### Pay Later Messaging and button on a webpage [#pay-later-messaging-and-button-on-a-webpage]

![Example](https://www.paypalobjects.com/ppdevdocs/img/docs/pay-later/commerce-platforms/genecommerce/example-web.png)

### Pay Later Messaging and button on a mobile device [#pay-later-messaging-and-button-on-a-mobile-device]

![Example](https://www.paypalobjects.com/ppdevdocs/img/docs/pay-later/commerce-platforms/genecommerce/example-mobile.png)

## Enable the messaging and button [#enable-the-messaging-and-button]

To enable the Pay Later Messaging and button, complete the following:

> **Note:** **Note:** Make sure you have the [Gene Commerce plugin](https://marketplace.magento.com/paypal-module-braintree.html) activated.

### Access the settings [#access-the-settings]

1. Login to the Magento admin portal.

2. Go to **Stores** > **Configuration**.

3. Go to **Sales** > **Payment Methods**.

4. Select **Configure** next to **Braintree Payments**.

### Configure the plugin [#configure-the-plugin]

1. Title: When buyers enter their payment information (credit/debit card), the title is how the payment method listed is featured.
   ![Example](https://www.paypalobjects.com/ppdevdocs/img/docs/pay-later/commerce-platforms/genecommerce/braintree-basic-settings.png)

2. Environment: To test your plugin and settings, select **Sandbox**. To go live, select **Production**.

3. Payment Action: Choose between **Authorize** (authorize payment only, then delayed capture) or **Intent Sale** (immediate capture).

4. Enable **Card Payments**: Set to **Yes** to accept credit card payments through Braintree.

5. Enable **PayPal through Braintree**: Set to **Yes** to accept PayPal payments (including Pay Later) through Braintree.

6. Enable **PayPal Credit through Braintree**: Set to **Yes** to show the blue PayPal Credit button where eligible.

7. Enable **PayPal Pay Later through Braintree**: Set to **Yes** to accept Pay Later Messaging in the US.

8. Enable **Vault for Card Payments**: Set to **Yes** to vault credit card payment methods through Braintree.
   ![Example](https://www.paypalobjects.com/ppdevdocs/img/docs/pay-later/commerce-platforms/genecommerce/braintree-card-payments.png)

9. Enable **Vault CVV Re-verification**: When using a vaulted method, require usage of CVV.

> **Note:** **Note:** Do you have your [Braintree Credentials](https://articles.braintreepayments.com/control-panel/important-gateway-credentials)? Learn how to access your Merchant ID, public key, and private key.

## Advanced Braintree settings [#advanced-braintree-settings]

If you need to configure a Merchant Account ID, add that to **Merchant Account ID**.

## Configure PayPal buttons [#configure-paypal-buttons]

Go to **PayPal through Braintree** and change the **Customise** button to **Yes**. Customisable options include:

1. Shape and color

2. Location: Mini-cart and cart, checkout, or product page

## Pay Later Messaging [#pay-later-messaging]

When **Pay Later** is set to **Yes**, messaging is enabled by default. It appears on the product pages, mini-cart and cart, and checkout pages.

![Example](https://www.paypalobjects.com/ppdevdocs/img/docs/pay-later/commerce-platforms/genecommerce/braintree-product-page.png)

Messaging can be toggled on and off. To adjust this, go to **PayPal through Braintree** > **Product Page / Mini-Cart & Cart / Checkout Page** > **Enable PayPal Pay Later message on product page**.

## See also [#see-also]

[See the Magento documentation](https://marketplace.magento.com/paypal-module-braintree.html) to learn about eligibility and technical specifications for Pay Later offers through Braintree Payments.

[Return to Commerce Platforms](/v5/pay-later/commerce-platforms)
