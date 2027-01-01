<!-- Source URL: https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud/implementation-guide -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe app for Salesforce B2C Commerce implementation guide

## Set up Business Manager

The Stripe app for Salesforce B2C Commerce (LINK Cartridge) requires several cartridges for full functionality. Additionally, controller and SFRA support is broken out into two separate cartridges, which necessitates the installation and use of one or the other models.

Import all three cartridges into UX studio and associate them with a Server Connection.

### Site cartridge assignment

1. Navigate to **Administration > Sites > Manage Sites**.
2. Click the site name for the storefront site you want to add Stripe functionality to.
3. Select the **Settings** tab.
4. For Storefront Reference Architecture (SFRA), add `app_stripe_sfra:int_stripe_sfra:int_stripe_core` to the cartridge path.

Repeat these steps for each storefront site where you want to implement Stripe.

### Business Manager cartridge assignment

1. Navigate to **Administration > Sites > Manage Sites**.
2. Click the **Business Manager Site** and then the **Manage the Business Manager site** link.
3. Add `int_stripe_core` to the cartridge path.

### Metadata import

1. Navigate to the metadata folder of the project and open the `stripe_site_template` folder.
2. Open the `sites` folder and edit the `siteIDHere` folder to the site ID of the site you want.
3. Add a folder for each site you want Stripe on.
4. Navigate to **Administration > Site Development > Site Import & Export**.
5. Compress the `stripe_site_template` folder into a ZIP file and import it.

### Build Stripe styling

If necessary, update the path to your base SFRA installation in `package.json` from the same root folder.

Normally, there’s a top-level project folder in which the repositories of the SFRA base cartridge and all required plugins, libraries, and any other LINK cartridges are cloned. If you cloned the Stripe cartridge into that folder as well, you don’t need to update the `paths.base` property. If you haven’t cloned the cartridge into that folder, update the `paths.base` property in `package.json` with the relative path to the local directory containing the Storefront Reference Architecture repository. The following is the default `paths.base` value:

```json
"paths": {
  "base": "../storefront-reference-architecture/cartridges/app_storefront_base/"
}
```

After you’re certain `package.json` has the correct path to SFRA cartridges, run the `npm run compile:scss` command from the root folder of the Stripe repository.

### Add new payment processors

The Stripe cartridge uses two payment processors. `STRIPE_CREDIT` handles credit card payments only, while `STRIPE_APM` handles payment methods through [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

#### Credit payment processor

1. Go to **Merchant Tools > Ordering > Payment Processors** and click **New**.
2. In the new window, set the ID to `STRIPE_CREDIT` and click **Apply**.

#### APM payment processor

1. Go to **Merchant Tools > Ordering > Payment Processors** and click **New**.
2. In the new window, set the ID attribute to value `STRIPE_APM` and click **Apply**.

### Update payment methods

Go to **Merchant Tools > Ordering > Payment Methods**, click the **CREDIT\_CARD** payment method, and select the **STRIPE\_CREDIT** payment processor in the dropdown under the **CREDIT\_CARD** details section.

For dynamic payment methods or the Payment Request Button, enable **STRIPE\_APM\_METHODS** to include payment methods supported by Stripe. See the [payment methods guide](https://stripe.com/guides/payment-methods-guide) for more details.

The Payment Request Button is deprecated and isn’t supported in Stripe.js `endive` or later. To maintain an existing integration, enable **STRIPE\_PAYMENT\_REQUEST\_BTN** and set **Stripe API URL** to the `dahlia` URL in [Configuration](https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud/implementation-guide.md#configuration). [Migrate to the Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element/migration.md).

## Install the Stripe Salesforce Commerce app

Use Stripe Apps to bolster security and simplify the use of distinct restricted keys for each integration with your Stripe account. Install the Stripe app and acquire the newly generated secret and publishable [keys](https://docs.stripe.com/keys.md) for your integration with the Salesforce Commerce connector so you don’t need to manually create your own restricted key or use a secret key. To integrate the Salesforce Commerce app and reinforce your account’s security infrastructure:

1. Go to the [Stripe App Marketplace](https://marketplace.stripe.com/), then click [Install the Salesforce Commerce app](https://marketplace.stripe.com/apps/install/link/com.stripe.SalesforceCommerce).
2. Select the Stripe account where you want to install the app.
3. Review and approve the app permissions, install the app in a testing environment or in live mode, then click **Install**.
4. After you install the app, store the keys in a safe place where you won’t lose them. To help yourself remember where you stored it, you can [leave a note on the key in the Dashboard](https://docs.stripe.com/keys.md#reveal-an-api-key).
5. Use the newly generated publishable key and secret key to finish the app configuration.
6. To manage the app or generate new security keys after installation, go to the application settings page in a [sandbox](https://dashboard.stripe.com/test/apps/installed/com.stripe.SalesforceCommerce) or in [live mode](https://dashboard.stripe.com/apps/installed/com.stripe.SalesforceCommerce).

## Configuration

Update **Merchant Tools > Site Preferences > Custom Site Preferences > Stripe Configurations** with site-specific values.

- Populate the Stripe secret API key with the values from the Stripe Salesforce Commerce app.

- Populate the publishable API key with the values from the Stripe Salesforce Commerce app.

- **Is this SFRA installation**: Set to `yes` if the current site is using SFRA.

- **Capture Funds on a Stripe charge**: The default value is `true` (Yes). Set to `false` (No) to authorize Stripe charges instead.

- **Stripe card element CSS style**: Set the CSS styling that the card element button inherits to fit within the overall storefront styles (for example, `{"base": {"fontFamily": "Arial, sans-serif","fontSize": "14px","color": "#C1C7CD"},"invalid": {"color": "red" } }`).

- **Stripe API URL**: `https://js.stripe.com/endive/stripe.js`. For existing Payment Request Button integrations, use `https://js.stripe.com/dahlia/stripe.js` instead.

- **Stripe Payment Request Button style**: For the payment request button, select the limited CSS styling for the button. Refer to [styling the element](https://docs.stripe.com/stripe-js/elements/payment-request-button.md#styling-the-element) for more details.

- **Apple Pay verification string**: Enter the Apple verification string provided from the Stripe Dashboard. This is a one-time enablement. The Stripe console proxies the Apple Pay for a web verification string upon setup. Configure this in the sandbox if using the Payment Request Button as a form of payment on the storefront.

- **Country code (Stripe Payment Request Button)**: This is the default country code (for example, US) for the Payment Request Button. You might need to customize on a multi-country single site to dynamically pass the country code rather than the site preference. Refer to [creating a payment request instance](https://docs.stripe.com/stripe-js/elements/payment-request-button.md) for more details.

- **Stripe webhook signing secret**: Enter the *webhook* (A configurable endpoint that executes when it receives certain event notifications from an event destination) signing secret provided by the Stripe Dashboard. Stripe signs webhook events and passes a validation to SFCC. SFCC validates the contents of the message using this secret.

- **Stripe allowed webhook statuses**: Configure the [allowed statuses](https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud/implementation-guide.md#stripe-dashboard-set-up) for webhooks to respond to.
![](https://b.stripecdn.com/docs-statics-srv/assets/configuration-webhook-statuses.01dca58aedb406537570122a457afa09.png)
  
- **Stripe enabled**: Enables or disables the cartridge.

## Stripe quick setup

Alternatively, you can configure Stripe in Business Manager using **Stripe Quick Setup**

1. Log in to your Business Manager.
2. Search for “Stripe Quick Setup” within **Business Manager** under **Administration**.
3. Select the sites that you want to configure Stripe for.
4. Enter your `Stripe Publishable Key` and `Restricted Access key` retrieved from the Stripe Salesforce Commerce app.
5. Click **Quick Setup**.

## Set up Apple Pay 

For Apple Pay:

Update `RedirectURL.js`:

```javascript
server.extend(page);

server.replace('Start', function (req, res, next) {
  const URLRedirectMgr = require('dw/web/URLRedirectMgr');

  // Intercept the incoming path request
  if (URLRedirectMgr.getRedirectOrigin() === '/.well-known/apple-developer-merchantid-domain-association') {
    res.render('stripe/util/apple');
    return next();
  }

  const redirect = URLRedirectMgr.redirect;
  const location = redirect ? redirect.location : null;
  const redirectStatus = redirect ? redirect.getStatus() : null;

  if (!location) {
    res.setStatusCode(404);
    res.render('error/notFound');
  } else {
    if (redirectStatus) {
      res.setRedirectStatus(redirectStatus);
    }
    res.redirect(location);
  }

  return next();
});
```

Set up an alias to one of the sites on the sandbox temporarily so that the domain can be verified in the Stripe Dashboard. The alias needs to be something like this:

```json
{
  "__version": "1",
    "settings": {
      "http-host": "your.sandbox.domain.demandware.net",
      "https-host": "your.sandbox.domain.demandware.net",
      "default": "true",
      "site-path": "/"
  },
  "your.sandbox.domain.demandware.net": [
    {
      "locale": "en_GB",
      "if-site-path": "/"
    }
  ]
}
```

The locale value needs to be a locale that isn’t disabled.

1. On the [Payment method domains page](https://dashboard.stripe.com/settings/payment_method_domains), click **Add a new domain**.
2. Enter your domain name.
3. Click **Save and continue**.
4. Download the [domain association file](https://stripe.com/files/apple-pay/apple-developer-merchantid-domain-association).
5. Host the file at `/.well-known/apple-developer-merchantid-domain-association`. For example, if you register `https://example.com`, make that file available at `https://example.com/.well-known/apple-developer-merchantid-domain-association`.
6. Click **Verify**.

## Update storefront code

The base LINK cartridge code contains support for all credit cards supported by Stripe. The list of allowed cards on the storefront is still limited by the Credit/Debit Cards list in Business Manager (**Merchant Tools** > **Ordering** > **Payment Methods** > **Credit/Debit Cards**).

Make the following updates to the Storefront Code. Examples provided are based on SFRA version 4.4. The following sections detail the customizations made to SFRA code.

There are many controller endpoints that you append instead of replace. These aren’t covered because we expect them to work without doing anything.

Controller updates are only required for replaced endpoints, as you might have already replaced that endpoint in your integration. Use the changes made to the base cartridge and add them to your already replaced controller. If you haven’t extended or replaced these endpoints, you don’t need to do anything.

### Controller: CheckoutServices.js 

Path: `app_stripe_sfra/cartridge/controllers/CheckoutServices.js`

Remove the payment method validation in the `SubmitPayment` endpoint:

```javascript
if (!paymentMethodID && currentBasket.totalGrossPrice.value > 0) {
  const noPaymentMethod = {};

  noPaymentMethod[billingData.paymentMethod.htmlName] = Resource.msg(
    'error.no.selected.payment.method',
    'payment',
    null
  );

  delete billingData.paymentInformation;
  res.json({
    form: billingForm,
    fieldErrors: [noPaymentMethod],
    serverErrors: [],
    error: true
  });
  return;
}

```

Update the order creation code:

```javascript

const stripeCheckoutHelper = require('int_stripe_core').getCheckoutHelper();
const order = stripeCheckoutHelper.createOrder(currentBasket);

if (!order) {
  res.json({
    error: true,
    errorMessage: Resource.msg('error.technical', 'checkout', null),
  });
  return next();
}
```

Update the order placement code:

```javascript
var isAPMOrder = stripeCheckoutHelper.isAPMORder(order);

if (!isAPMOrder) {
  var stripePaymentInstrument = stripeCheckoutHelper.getStripePaymentInstrument(order);

  if (stripePaymentInstrument && order.custom.stripeIsPaymentIntentInReview) {
    res.json({
      error: false,
      orderID: order.orderNo,
      orderToken: order.orderToken,
      continueUrl: URLUtils.url('Order-Confirm').toString()
    });

    return next();
  }
  // Places the order
  const fraudDetectionStatus = hooksHelper(
    'app.fraud.detection',
    'fraudDetection',
    currentBasket,
    require('*/cartridge/scripts/hooks/fraudDetection').fraudDetection
  );

  if (fraudDetectionStatus.status === 'fail') {
    Transaction.wrap(function () {
      OrderMgr.failOrder(order);
    });

    // Fraud detection failed
    req.session.privacyCache.set('fraudDetectionStatus', true);

    res.json({
      error: true,
      cartError: true,
      redirectUrl: URLUtils.url('Error-ErrorCode', 'err', fraudDetectionStatus.errorCode).toString(),
      errorMessage: Resource.msg('error.technical', 'checkout', null),
    });
    return next();
  }
  COHelpers.sendConfirmationEmail(order, req.locale.id);

  // Reset usingMultiShip after successful Order placement
  req.session.privacyCache.set('usingMultiShip', false);

  res.json({
    error: false,
    orderID: order.orderNo,
    orderToken: order.orderToken,
    continueUrl: URLUtils.url('Order-Confirm').toString()
  });

  return next();
}
```

### Controller: PaymentInstruments.js 

Path: `app_stripe_sfra/cartridge/controllers/PaymentInstruments.js`

Replace the `DeletePayment` endpoint with the following code:

```javascript
server.replace('DeletePayment', function(req, res, next) {
  var stripeHelper = require ('int_stripe_core').getStripeHelper();
  var wallet = stripeHelper.getStripeWallet(customer);
  var UUID = req.querystring.UUID;
  wallet.removePaymentInstrument({ custom: { stripeId: UUID }});

  res.json({  UUID: UUID });
  next();
});
```

### Controller: RedirectURL.js 

Path: `app_stripe_sfra/cartridge/controllers/RedirectURL.js`

Add the following code to the `Start` function:

```javascript
server.replace('Start', function (req, res, next) {
  const URLRedirectMgr = require('dw/web/URLRedirectMgr');

  // Intercept the incoming path request
  if (URLRedirectMgr.getRedirectOrigin() === '/.well-known/apple-developer-merchantid-domain-association') {
    res.render('stripe/util/apple');
    return next();
  }

  const redirect = URLRedirectMgr.redirect;
  const location = redirect ? redirect.location : null;
  const redirectStatus = redirect ? redirect.getStatus() : null;

  if (!location) {
    res.setStatusCode(404);
    res.render('error/notFound');
  } else {
    if (redirectStatus) {
      res.setRedirectStatus(redirectStatus);
    }
    res.redirect(location);
  }

  return next();
});
```

## External interfaces

Stripe functionality relies on external calls to Stripe services. All external interfaces use the service framework to communicate with the Stripe API.

Stripe accounts are free to create and use. Most communications with Stripe services are logged and accessible in the [Stripe Dashboard](https://dashboard.stripe.com). We recommend that you use the Stripe Dashboard to monitor and test your integration. You can find the main configuration for integration of the Stripe services under **Administration** > **Operations** > **Services** with a different service for each external call:

- `stripe.http.addCard`
- `stripe.http.authorizePayment`
- `stripe.http.createCharge`
- `stripe.http.createCustomer`
- `stripe.http.deleteCard`
- `stripe.http.fetchCustomerCards`
- `stripe.http.fetchCustomerSources`
- `stripe.http.refundCharge`
- `stripe.http.retrieveCustomer`
- `stripe.http.service`
- `stripe.http.updateCard`

All of these services use the same profile and credentials. What might differ is the log name prefix, and whether the communication log is enabled.

## Stripe Payment Element

Stripe cartridge supports Stripe Payment Element as a payment method.

The Payment Element is an embedded UI component that lets you accept over 25 payment methods with a single integration.
![](https://b.stripecdn.com/docs-statics-srv/assets/Payment-Element-SPM-Link.1cf2bf285665f1c139d20d08e6969ea0.png)

To enable the Payment Element, go to **Business Manager > Merchant Tools > Ordering > Payment Methods** and enable the payment method with ID set to `STRIPE_PAYMENT_ELEMENT`. In your storefront at **Checkout** > **Payment**, you have a widget with all payment methods enabled in the Stripe [Dashboard](https://dashboard.stripe.com/settings/payment_methods).

When you enable Payment Element in Business Manager, it can replace all other payment methods. You can disable all payment methods and use `STRIPE_PAYMENT_ELEMENT` instead.

To enable saving of payment methods for future use from the Stripe Payment Element, go to **Business Manager > Custom Preferences > Stripe Configs** and set **Stripe Payment Element: Enable Save Payment Method for Future Purchases** to `Yes`.

To display a list of saved payment methods in checkout, go to **Business Manager > Payment Methods** and enable the `CREDIT_CARD` payment method. When it’s enabled with `STRIPE_PAYMENT_ELEMENT`, the credit card tab includes a list saved cards (if any).

## Stripe Radar insights display

Stripe LINK cartridge supports the Radar insights view to show risk insights within the **Orders** section of Business Manager. [Radar](https://docs.stripe.com/radar.md) provides real-time fraud protection and requires no additional development time.
![](https://b.stripecdn.com/docs-statics-srv/assets/radar-insights-sfcc.bc57c92d0232d38564a8d68fdb0fa94e.png)

To enable the insights display, go to **Business Manager > Merchant Tools > Custom Preferences > Stripe Configs** and set **Risk Score Data** to `Yes`.

## See also

- [User guide](https://docs.stripe.com/use-stripe-apps/salesforce-commerce-cloud/user-guide.md)
