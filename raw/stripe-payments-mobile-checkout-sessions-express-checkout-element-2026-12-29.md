<!-- Source URL: https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Express Checkout Element

Show multiple express payment buttons with a single mobile component.

The Express Checkout Element accepts payments through express payment buttons for supported wallets, including Apple Pay, Google Pay, and Link.

This integration uses the [Checkout Sessions API](https://docs.stripe.com/api/checkout/sessions.md) and supports one-time payments during the private preview. See [private preview limitations](https://docs.stripe.com/payments/mobile/checkout-sessions.md#private-preview-limitations) before choosing your integration.

If your checkout uses the Payment Intents API, [migrate to Checkout Sessions](https://docs.stripe.com/payments/mobile/checkout-sessions/migrate-from-payment-intents.md) before adding the Express Checkout Element.

With this integration, you can:

- Display [eligible express payment methods](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element.md#payment-methods) in one component.
- Customize [button layout, type, theme, and corner radius](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#customize-buttons).
- Add express payments to an existing Payment Element integration by reusing the same [Checkout Session](https://docs.stripe.com/api/checkout/sessions.md) and controller.
- Accept only express payments without rendering a Payment Element or a separate Pay button.

When a customer completes a wallet flow, the Express Checkout Element confirms the Checkout Session and reports the payment result to your app.

### Want access to Mobile Checkout Elements?

Mobile Checkout Elements is in private preview. Share your email address to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element" \
  -d '{"email": "EMAIL", "preview": "elements_beta_preview"}'
```
![iPhone and Android checkout screens for the Powdur sample store. Below each app's order summary, the Express Checkout Element shows two buttons side by side: Apple Pay and Link on the iPhone, and Link and Google Pay on the Android phone.](https://b.stripecdn.com/docs-statics-srv/assets/express-checkout-element-ios-android.4e1ef9344e3be3aaf39e99149c4bcace.png)

## Start with a guide 

For an in-depth guide on setting up and integrating Express Checkout Element, see [Accept a payment with the Express Checkout Element](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md).

To build a checkout that combines express payments with the Payment, Shipping Address, or Currency Selector Elements, follow [Build a checkout page with multiple Elements](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md).

## Payment methods 

The Element displays eligible payment methods based on the customer’s device and wallet setup, your payment method settings, and the Element configuration. Available methods vary by platform: 

Use the Mobile Checkout Elements SDK for your platform: 

| Platform | Express payment methods | Presentation |
| --- | --- | --- |
| [iOS](https://docs.stripe.com/sdks/ios.md) | Apple Pay and Link | UIKit or SwiftUI |
| [Android](https://docs.stripe.com/sdks/android.md) | Google Pay and Link | Jetpack Compose |
| [React Native](https://docs.stripe.com/sdks/react-native.md) | Apple Pay on iOS, Google Pay on Android, and Link | React Native components |

For wallet setup requirements and Checkout Session compatibility, see [Enable payment methods](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#enable-payment-methods).

## Speed up the checkout process 

If you already know your customer’s email address or phone number, pass those details to help Link recognize returning customers. When Link recognizes a returning customer, it personalizes the Link button.

**On your server**: When you create the Checkout Session, set [customer_email](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer_email) or pass [customer](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer) with a `Customer` that has an email address. The client SDK can’t change a server-provided email. If you provide the email on your server, omit `defaults.email` and don’t call `updateEmail` for that Session. You can still set `defaults.phone`.

**In your app**: If you don’t provide the email on your server, use `defaults.email` to set an initial email address. Omit `customer_email` from the integration guide’s [Create a Checkout Session example](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#create-checkout-session), and don’t pass a `Customer` that already has an email. Use `defaults.phone` if you already know the customer’s phone number. To collect or edit the email in your app, see [Provide the customer email](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#collect-email).

Add these defaults to your Checkout Elements controller configuration before initializing or configuring the controller. Keep your [existing Express Checkout Element configuration](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#configure-express-checkout).

#### iOS

```swift
configuration.defaults.email = "jenny.rosen@example.com"
configuration.defaults.phone = "+15555550123"
```

#### Android

```kotlin
configuration.defaults(
    CheckoutElementsController.Configuration.Defaults()
        .email("jenny.rosen@example.com")
        .phone("+15555550123")
)
```

#### React Native

Include these defaults in the options returned by `getConfiguration`.

```tsx
defaults: {
  email: 'jenny.rosen@example.com',
  phone: '+15555550123',
},
```
