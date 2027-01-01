<!-- Source URL: https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment?platform=ios -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Accept a payment with the Express Checkout Element

Use a single integration to accept payments through express payment buttons.

The [Express Checkout Element](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element.md) accepts payments through express payment buttons for supported wallets, including Apple Pay, Google Pay, and Link.

Customers see different payment buttons depending on their device, wallet setup, your payment method settings, and Element configuration. When a customer completes the wallet flow, the Express Checkout Element confirms the Checkout Session. You don’t need a separate Pay button for express payments.

The Express Checkout Element reads the Checkout Session to determine which payment methods are available and displays line items and total amount in Apple Pay and Google Pay.

To add express payments to an existing Payment Element integration or combine multiple Elements, follow [Build a checkout page with multiple Elements](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#express-checkout).

This guide uses Checkout Sessions. If your checkout uses Payment Intents, [migrate to Checkout Sessions](https://docs.stripe.com/payments/mobile/checkout-sessions/migrate-from-payment-intents.md) first.

### Want access to Mobile Checkout Elements?

Mobile Checkout Elements is in private preview. Share your email address to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment" \
  -d '{"email": "EMAIL", "preview": "elements_beta_preview"}'
```

# iOS


## Set up Stripe [Server-side] [Client-side]

First, you need a Stripe account. [Register now](https://dashboard.stripe.com/register).

### Server-side 

This integration requires endpoints on your server that talk to the Stripe API. The server examples in this guide use Node.js with Express. Install the official [Stripe Node.js library](https://github.com/stripe/stripe-node) and Express:

```bash
npm install stripe express
```

If your server uses another language, use the [official library](https://docs.stripe.com/sdks/server-side.md) for that language.

### Client-side 

The [Stripe iOS SDK](https://github.com/stripe/stripe-ios) is open source, [fully documented](https://stripe.dev/stripe-ios/index.html), and compatible with apps supporting iOS 13 or above.

#### Swift Package Manager

To install the SDK, follow these steps:

1. In Xcode, select **File** > **Add Package Dependencies…** and enter `https://github.com/stripe/stripe-ios-spm` as the repository URL.
2. Select the latest version number from our [releases page](https://github.com/stripe/stripe-ios/releases).
3. Add the **StripePaymentSheet** product to the [target of your app](https://developer.apple.com/documentation/swift_packages/adding_package_dependencies_to_your_app).

#### Carthage

1. If you haven’t already, install the latest version of [Carthage](https://github.com/Carthage/Carthage#installing-carthage).
2. Add this line to your `Cartfile`:
   ```cartfile
   github "stripe/stripe-ios"
   ```
3. Follow the [Carthage installation instructions](https://github.com/Carthage/Carthage#if-youre-building-for-ios-tvos-or-watchos). Make sure to embed all of the required frameworks listed [here](https://github.com/stripe/stripe-ios/tree/master/StripePaymentSheet/README.md#manual-linking).
4. In the future, to update to the latest version of the SDK, run the following command:
   ```bash
   carthage update stripe-ios --platform ios
   ```

#### Manual Framework

1. Head to our [GitHub releases page](https://github.com/stripe/stripe-ios/releases/latest) and download and unzip **Stripe.xcframework.zip**.
2. Drag **StripePaymentSheet.xcframework** to the **Embedded Binaries** section of the **General** settings in your Xcode project. Make sure to select **Copy items if needed**.
3. Repeat step 2 for all required frameworks listed [here](https://github.com/stripe/stripe-ios/tree/master/StripePaymentSheet/README.md#manual-linking).
4. In the future, to update to the latest version of our SDK, repeat steps 1–3.

> For details on the latest SDK release and past versions, see the [Releases](https://github.com/stripe/stripe-ios/releases) page on GitHub. To receive notifications when a new release is published, [watch releases](https://help.github.com/en/articles/watching-and-unwatching-releases-for-a-repository#watching-releases-for-a-repository) for the repository.

You also need to set your [publishable key](https://dashboard.stripe.com/apikeys) so that the SDK can make API calls to Stripe. To get started, you can hardcode the publishable key on the client while you’re integrating, but fetch the publishable key from your server in production.

```swift
// Set your publishable key: remember to change this to your live publishable key in production
// See your keys here: https://dashboard.stripe.com/apikeys
STPAPIClient.shared.publishableKey = "<<YOUR_PUBLISHABLE_KEY>>"
```

Import the Checkout Session private-preview API from the Stripe PaymentSheet module:

```swift
@_spi(CheckoutSessionPreview) import StripePaymentSheet
```

Private-preview API names and behavior can change before public preview.

## Enable payment methods

The Element displays eligible payment methods based on your [payment method settings](https://dashboard.stripe.com/settings/payment_methods), Element configuration, and the customer’s device and wallet setup. Stripe determines button order from the Session, filtered for eligibility and layout capacity. 

### Payment method availability 

Each payment method has its own setup requirements and display controls. To hide a button, see [Hide a payment method](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#hide-payment-method).

#### Apple Pay

To enable Apple Pay across Checkout Elements, complete [Apple Pay setup](https://docs.stripe.com/apple-pay.md?platform=ios#setup) and configure the shared Apple Pay merchant identifier in [Configure the Express Checkout Element](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#configure-express-checkout).

The Express Checkout Element displays Apple Pay when the customer’s device and wallet are eligible.

#### Link

Link displays by default when eligible.

Link isn’t available in the Express Checkout Element when the Checkout Session requires a shipping address or calculates automatic tax from the billing address. The web-based Link fallback also isn’t available when the Session requires a billing address.

When no payment methods are eligible, the Element renders no content. Keep another payment path available or explain why express payment isn’t available. You can [observe availability](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#observe-availability) to hide surrounding labels or separators.

## Set up a return URL [Client-side]

The customer might navigate away from your app to authenticate (for example, in Safari or their banking app). To allow them to automatically return to your app after authenticating, [configure a custom URL scheme](https://developer.apple.com/documentation/xcode/defining-a-custom-url-scheme-for-your-app) and set up your app delegate to forward the URL to the SDK. Stripe doesn’t support [universal links](https://developer.apple.com/documentation/xcode/allowing-apps-and-websites-to-link-to-your-content).

#### SceneDelegate

#### Swift

```swift
// This method handles opening custom URL schemes (for example, "your-app://stripe-redirect")
func scene(_ scene: UIScene, openURLContexts URLContexts: Set<UIOpenURLContext>) {
    guard let url = URLContexts.first?.url else {
        return
    }
    let stripeHandled = StripeAPI.handleURLCallback(with: url)
    if (!stripeHandled) {
        // This was not a Stripe url – handle the URL normally as you would
    }
}

```

#### AppDelegate

#### Swift

```swift
// This method handles opening custom URL schemes (for example, "your-app://stripe-redirect")
func application(_ app: UIApplication, open url: URL, options: [UIApplication.OpenURLOptionsKey: Any] = [:]) -> Bool {
    let stripeHandled = StripeAPI.handleURLCallback(with: url)
    if (stripeHandled) {
        return true
    } else {
        // This was not a Stripe url – handle the URL normally as you would
    }
    return false
}
```

#### SwiftUI

#### Swift

```swift

@main
struct MyApp: App {
  var body: some Scene {
    WindowGroup {
      Text("Hello, world!")
        .onOpenURL { incomingURL in
          let stripeHandled = StripeAPI.handleURLCallback(with: incomingURL)
          if (!stripeHandled) {
            // This was not a Stripe url – handle the URL normally as you would
          }
        }
    }
  }
}
```

This guide uses `my-app://stripe-redirect` as the return URL. Add `my-app` to your app’s **URL Types**, and pass the same URL as `returnURL` in `CheckoutElementsController.Configuration` when you configure the controller.

## Create a Checkout Session [Server-side]

You must have access to the Mobile Checkout Elements private preview and use API version `2026-03-25.preview` or a later preview version. Set your server SDK’s API version explicitly, including the `.preview` suffix.

On your server, [create a Checkout Session](https://docs.stripe.com/api/checkout/sessions/create.md) when the customer starts checkout. Set [ui_mode](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-ui_mode) to `mobile_elements` and provide at least one item in [items](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-items) with its [type](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-items-type) set to `one_time_price`.

The Checkout Session must have a valid customer email before confirmation. This guide provides the email on the server: pass a [Customer](https://docs.stripe.com/api/customers.md) with an email or set [customer_email](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer_email), as shown in the example.

```javascript
// Don't put any keys in code. See /keys-best-practices.
const express = require('express');
const stripe = require('stripe')(process.env.STRIPE_SECRET_KEY, {
  apiVersion: '2026-12-16.preview',
});

const app = express();
app.use(express.json());

app.post('/create-checkout-session', async (req, res) => {
  try {
    const session = await stripe.checkout.sessions.create({
      ui_mode: 'mobile_elements',
      customer_email: 'jenny.rosen@example.com',
      items: [
        {
          type: 'one_time_price',
          one_time_price: {
            items: [
              {
                price_data: {
                  currency: 'usd',
                  unit_amount: 5000,
                  product_data: {
                    name: 'Painting class fee',
                    description: '1-hour painting class',
                  },
                },
                quantity: 1,
              },
            ],
          },
        },
      ],
    });

    res.json({
      clientSecret: session.client_secret,
      publishableKey: '<<YOUR_PUBLISHABLE_KEY>>',
    });
  } catch (error) {
    res.status(500).json({error: error.message});
  }
});

app.listen(4242, () => console.log('Listening on port 4242'));
```

Your app calls this endpoint when the customer starts checkout and uses the returned `clientSecret` to load the Session. The response also includes your publishable key, so your app can get both values in one request.

Before you run the server, set the `STRIPE_SECRET_KEY` environment variable to your secret key. In production, load the secret key from a secrets manager or a secure environment variable. See [best practices for managing secret keys](https://docs.stripe.com/keys-best-practices.md).

The private preview supports the `one_time_price` type only.

## Configure the Express Checkout Element [Client-side]

Configure the Element with a completion handler for payment results, then initialize the controller.

To speed up checkout with Link, [provide known customer email addresses and phone numbers](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element.md#pass-email).

To display Apple Pay, [configure your app for Apple Pay](https://docs.stripe.com/apple-pay.md?platform=ios#setup) and replace `merchant.com.example` with your Apple merchant identifier. This enables Apple Pay for both the Express Checkout Element and Payment Element.

Link displays by default when available, subject to [Checkout Session feature compatibility](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#enable-payment-methods). You can also [customize the buttons](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#customize-buttons) or [hide a payment method](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#hide-payment-method) in this configuration.

```swift
@_spi(CheckoutSessionPreview) import StripePaymentSheet

@MainActor
func createCheckout(
    clientSecret: String,
    onExpressCheckoutResult: @escaping (CheckoutElementsController.ConfirmResult) -> Void
) async throws -> CheckoutElementsController {
    var configuration = CheckoutElementsController.Configuration(
        clientSecret: clientSecret,
        returnURL: "my-app://stripe-redirect"
    )
    configuration.applePayMerchantId = "merchant.com.example"
    var expressCheckout = ExpressCheckoutElement.Configuration(
        completion: onExpressCheckoutResult
    )
    expressCheckout.applePayConfiguration.buttonType = .buy
    configuration.expressCheckoutElement = expressCheckout

    return try await CheckoutElementsController(configuration: configuration)
}
```

Catch initialization errors and display `error.localizedDescription` before showing the checkout. In these examples, `showError` represents your app’s UI for displaying the message, such as an alert or inline text:

```swift
Task {
    do {
        let checkout = try await createCheckout(
            clientSecret: clientSecret,
            onExpressCheckoutResult: handleExpressCheckoutResult
        )
        showCheckout(checkout)
    } catch {
        showError(error.localizedDescription)
    }
}
```

If you update the Session later, also display `error.localizedDescription` when an update fails.

## Display the Express Checkout Element [Client-side]

After the controller loads, get the Element and add its view to your checkout.

#### UIKit

Add the Element’s UIKit view to your checkout container:

```swift
func addExpressCheckout() {
    let expressCheckoutView = checkout.getExpressCheckoutElement().uiView
    expressCheckoutView.translatesAutoresizingMaskIntoConstraints = false
    contentStackView.addArrangedSubview(expressCheckoutView)
}
```

#### SwiftUI

Observe the controller in the view that displays the checkout:

```swift
import SwiftUI
@_spi(CheckoutSessionPreview) import StripePaymentSheet

struct ExpressCheckoutView: View {
    @ObservedObject var checkout: CheckoutElementsController

    var body: some View {
        checkout.getExpressCheckoutElement().view
    }
}
```

When no payment methods are available, provide another checkout path or explain why express payment isn’t available. To hide surrounding labels or separators, [observe available payment methods](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#observe-availability).

## Handle payment results [Client-side]

Handle results in the completion handler you pass to `ExpressCheckoutElement.Configuration`. The Element calls it after the customer completes the wallet flow. Your app doesn’t need to call `checkout.confirm()` for express payments. For a `.failed` result, display `error.localizedDescription` to the customer.

```swift
func handleExpressCheckoutResult(_ result: CheckoutElementsController.ConfirmResult) {
    switch result {
    case .completed(let paymentStatus):
        // Show an order confirmation. Fulfill from a webhook on your server.
        showOrderConfirmation(paymentStatus: paymentStatus)
    case .canceled:
        // Keep the checkout available so the customer can try again.
        break
    case .failed(let error):
        showError(error.localizedDescription)
    }
}
```

Use [Checkout Session webhooks](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md?platform=ios#fulfill-order) on your server to fulfill orders, rather than relying only on the client-side completion handler. [Verify webhook signatures](https://docs.stripe.com/webhooks.md#verify-events) before processing events to confirm they came from Stripe. If your server uses network allowlisting, allow requests from [Stripe’s public IP addresses](https://docs.stripe.com/ips.md#webhook-notifications).

## Test the integration

Before you go live, use your Stripe test API keys to test each enabled payment method on a supported device.

### Apple Pay

Use a real card in Apple Wallet with your test API keys. You can’t add Stripe test cards to Apple Wallet. We recognize test API keys and return a test card token without charging the card. See [test Apple Pay](https://docs.stripe.com/apple-pay.md?platform=ios#test-apple-pay).

### Test Link

> Don’t store real user data in *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes) Link accounts. Treat them as if they’re publicly available, because these test accounts are associated with your publishable key.

Link supports credit cards, debit cards, and qualified US bank account purchases.

You can create sandbox accounts for Link using any valid email address. The following table shows the fixed one-time passcode values that Stripe accepts for authenticating sandbox accounts:

| Value                               | Outcome                      |
| ----------------------------------- | ---------------------------- |
| Any other 6 digits not listed below | Success                      |
| 000001                              | Error, code invalid          |
| 000002                              | Error, code expired          |
| 000003                              | Error, max attempts exceeded |

### Check checkout behavior

Test successful payments, cancellation, and error handling. Confirm that your server receives the [checkout.session.completed](https://docs.stripe.com/api/events/types.md#event_types-checkout.session.completed) event and fulfills the order only after payment succeeds. Also test a device with no eligible wallet and verify that your UI provides another way to pay or explains why express payment isn’t available.

If your checkout displays other payment options, test those paths too. Test Sessions that require shipping or billing addresses and Sessions with automatic tax enabled. Check that the eligible buttons match the [payment method compatibility rules](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#enable-payment-methods) and that Apple Pay collects the required details.

## Optional: Hide a payment method [Client-side]

To hide Link:

```swift
var expressCheckout = ExpressCheckoutElement.Configuration(
    completion: handleExpressCheckoutResult
)
expressCheckout.linkConfiguration.display = .never
configuration.expressCheckoutElement = expressCheckout
```

To disable Apple Pay in all Checkout Elements, omit `configuration.applePayMerchantId`. You can’t hide Apple Pay only in Express Checkout while keeping it in the Payment Element. See [payment method availability](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#check-available-payment-methods).

## Optional: Observe available payment methods [Client-side]

Observe `checkout.session.availableExpressCheckoutPaymentMethods`, a `Set<ExpressCheckoutElement.PaymentMethod>` containing eligible methods (`.applePay` and `.link`). An empty set means no buttons display. Buttons aren’t available until the initial Session load completes. The set doesn’t expose [the Stripe-controlled display order](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#enable-payment-methods).

Use this state to hide surrounding labels or separators, animate the Element, or record which payment methods are available:

#### UIKit

Subscribe to the controller’s published Session to keep visibility up to date. Retain the Combine subscriptions for the lifetime of your view controller.

```swift
private var cancellables = Set<AnyCancellable>()

func observeExpressCheckoutAvailability() {
    let expressCheckoutView = checkout.getExpressCheckoutElement().uiView

    checkout.$session
        .receive(on: DispatchQueue.main)
        .sink { session in
            expressCheckoutView.isHidden =
                session.availableExpressCheckoutPaymentMethods.isEmpty
        }
        .store(in: &cancellables)
}
```

#### SwiftUI

```swift
struct ExpressCheckoutView: View {
    @ObservedObject var checkout: CheckoutElementsController

    var body: some View {
        VStack {
            if !checkout.session.availableExpressCheckoutPaymentMethods.isEmpty {
                checkout.getExpressCheckoutElement().view
                    .transition(.opacity.combined(with: .move(edge: .top)))
            }
        }
        .animation(
            .easeInOut,
            value: checkout.session.availableExpressCheckoutPaymentMethods
        )
    }
}
```


## Optional: Customize the buttons [Client-side]

Customize the button layout, type, theme, and corner radius to fit your checkout. Wallet providers control their logos and brand colors. 

Apply these options when [configuring the Element](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md#configure-express-checkout). Combine the options you need in the same configuration:

- On iOS, update `expressCheckout` before assigning it to `configuration.expressCheckoutElement`.
- On Android, add the builder calls to your `ExpressCheckoutElement.Configuration()` before passing it to `configuration.expressCheckoutElement(...)`.
- In React Native, add the fields to the `expressCheckoutElement` configuration returned by `getConfiguration`. Keep the existing `onResult` callback.

### Button layout 

By default, the Express Checkout Element arranges the available buttons in a single column within your app’s layout.

You can specify a grid layout with the `buttonLayout` options. `maxColumns` and `maxRows` each accept values from 1 through 10, or you can leave them unset for no limit. Choose a layout with enough space for all eligible buttons.

For example, allow up to two columns and one row:

#### iOS

```swift
expressCheckout.appearance.buttonLayout.maxColumns = 2
expressCheckout.appearance.buttonLayout.maxRows = 1
```

#### Android

```kotlin
val expressCheckout = ExpressCheckoutElement.Configuration()
    .appearance(
        ExpressCheckoutElement.Configuration.Appearance()
            .buttonLayout(
                ExpressCheckoutElement.Configuration.Appearance.ButtonLayout()
                    .maxColumns(2)
                    .maxRows(1)
            )
    )
```

#### React Native

```tsx
appearance: {
  buttonLayout: { maxColumns: 2, maxRows: 1 },
},
```

### Button type 

Choose a button type to set a supported call to action. Each wallet offers its own types.

#### Apple Pay

The default button type is `plain`. Apple Pay localizes the button text for the customer’s device.

For example, use the `buy` button type:

#### iOS

Set `applePayConfiguration.buttonType` to a `PKPaymentButtonType`:

```swift
expressCheckout.applePayConfiguration.buttonType = .buy
```

#### React Native

Set `applePay.buttonType` to a string:

```tsx
applePay: { buttonType: 'buy' },
```

| iOS value | React Native value | Call to action | Minimum iOS version |
| --- | --- | --- | --- |
| `.plain` | `plain` | None (Apple Pay logo only) | 8.3 |
| `.buy` | `buy` | “Buy with” | 8.3 |
| `.setUp` | `setUp` | “Set up” | 9.0 |
| `.inStore` | `inStore` | “Pay with” | 10.0 |
| `.donate` | `donate` | “Donate with” | 10.2 |
| `.checkout` | `checkout` | “Check Out with” | 12.0 |
| `.book` | `book` | “Book with” | 12.0 |
| `.subscribe` | `subscribe` | “Subscribe with” | 12.0 |
| `.reload` | `reload` | “Reload with” | 14.0 |
| `.addMoney` | `addMoney` | “Add Money with” | 14.0 |
| `.topUp` | `topUp` | “Top Up with” | 14.0 |
| `.order` | `order` | “Order with” | 14.0 |
| `.rent` | `rent` | “Rent with” | 14.0 |
| `.support` | `support` | “Support with” | 14.0 |
| `.contribute` | `contribute` | “Contribute with” | 14.0 |
| `.tip` | `tip` | “Tip with” | 14.0 |
| `.continue` | `continue` | “Continue with” | 15.0 |

Choose a type that matches the payment action. For example, `.setUp` is intended for adding a card to Apple Pay, while the Express Checkout Element starts a payment when tapped. See the [Apple Pay button guidelines](https://developer.apple.com/design/human-interface-guidelines/apple-pay#Using-Apple-Pay-buttons) for usage requirements.

#### Google Pay

The default button type is `pay`. Google Pay localizes the button text for the customer’s device.

For example, use the `buy` button type:

#### Android

Set `GooglePayConfiguration.buttonType` to a `ButtonType`:

```kotlin
val expressCheckout = ExpressCheckoutElement.Configuration()
    .googlePayConfiguration(
        ExpressCheckoutElement.Configuration.GooglePayConfiguration()
            .buttonType(
                ExpressCheckoutElement.Configuration.GooglePayConfiguration.ButtonType.Buy
            )
    )
```

#### React Native

Set `googlePay.buttonType` to a string:

```tsx
googlePay: { buttonType: 'buy' },
```

| Android value | React Native value | Call to action |
| --- | --- | --- |
| `Plain` | `plain` | None (Google Pay logo only) |
| `Book` | `book` | “Book with” |
| `Buy` | `buy` | “Buy with” |
| `Checkout` | `checkout` | “Checkout with” |
| `Donate` | `donate` | “Donate with” |
| `Order` | `order` | “Order with” |
| `Pay` | `pay` | “Pay with” |
| `Subscribe` | `subscribe` | “Subscribe with” |

See the [Google Pay Android button options](https://developers.google.com/pay/api/android/reference/request-objects#ButtonOptions) for usage requirements.

#### Link

Link controls its button content, which can vary with the available space and the customer’s account. You can’t configure its button type.

### Button theme 

Set `appearance.buttonTheme` to a value that contrasts with your checkout background. The theme doesn’t affect Link buttons, which retain their required brand styling. The default is `automatic`.

For example, use the dark theme on a light background:

#### iOS

```swift
expressCheckout.appearance.buttonTheme = .dark
```

#### Android

```kotlin
val expressCheckout = ExpressCheckoutElement.Configuration()
    .appearance(
        ExpressCheckoutElement.Configuration.Appearance()
            .buttonTheme(
                ExpressCheckoutElement.Configuration.Appearance.ButtonTheme.Dark
            )
    )
```

#### React Native

```tsx
appearance: {
  buttonTheme: 'dark',
},
```

| iOS value | Android value | React Native value | Button appearance |
| --- | --- | --- | --- |
| `.light` | `Light` | `light` | Light button for a dark background. |
| `.dark` | `Dark` | `dark` | Dark button for a light background. |
| `.automatic` | `Automatic` | `automatic` | Adapts to the system appearance on iOS and React Native. Contrasts with the current system theme on Android. |

### Corner radius 

Set the corner radius to control button rounding. The value is in points on iOS and density-independent pixels on Android.

#### iOS

```swift
expressCheckout.appearance.cornerRadius = 12
```

#### Android

```kotlin
val expressCheckout = ExpressCheckoutElement.Configuration()
    .appearance(
        ExpressCheckoutElement.Configuration.Appearance()
            .cornerRadiusDp(12f)
    )
```

#### React Native

```tsx
appearance: {
  borderRadius: 12,
},
```
