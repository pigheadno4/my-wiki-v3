<!-- Source URL: https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page?platform=ios -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Build a checkout with Mobile Checkout Elements

Build a native checkout in your app with Mobile Checkout Elements and the Checkout Sessions API.

Mobile Checkout Elements are modular UI components that you can combine to build a native checkout flow in your app.

This guide shows you how to combine the [Currency Selector Element](https://docs.stripe.com/payments/mobile/checkout-sessions/adaptive-pricing.md), [Express Checkout Element](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element.md), [Shipping Address Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#shipping-address), and [Payment Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#payment-element) so customers can pay with express payment options or a traditional payment form.

## How Elements work together

When you create multiple Elements for the same Checkout Session, they automatically share data and coordinate their behavior.

- The Shipping Address Element updates the address used to calculate taxes and totals.
- The Currency Selector Element updates the currency and amounts shown by the other Elements and your app.
- The Express Checkout Element and Payment Element share the same Checkout Session and coordinate confirmation so that only one Element confirms the payment.

Choose the Elements that match your checkout requirements. You don’t need to include all four. Configure the Elements you use with the same controller so they share the Checkout Session. In React Native, configure them with the same `useCheckoutElements` hook.

| Element | When to use it | How to use it |
| --- | --- | --- |
| [Currency Selector Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#currency-selector) | Let eligible customers choose between your integration currency and their local currency with [Adaptive Pricing](https://docs.stripe.com/payments/mobile/checkout-sessions/adaptive-pricing.md). | Place it near the order total so customers can review the amount in their selected currency before paying. It displays only when Adaptive Pricing is available. Render amounts from the latest Session so your order summary reflects currency changes. |
| [Express Checkout Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#express-checkout) | Offer express payments with Apple Pay on iOS, Google Pay on Android, and Link when available. | Place it before the standard payment options. It displays buttons based on device and payment method eligibility and confirms the Session as part of the wallet flow. Handle its confirmation result without requiring the customer to tap your **Pay** button afterward. Pair it with the Payment Element for customers who can’t or don’t want to use an express payment method. |
| [Shipping Address Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#shipping-address) | Collect a delivery address for orders that require shipping, or let customers edit an existing address. Omit it when you don’t need a shipping address or collect one with your own UI. | Add a control to present the address sheet when the customer adds or edits an address. Set the allowed shipping countries on the Session, and display the saved address and updated tax and totals from the latest Session before confirmation. |
| [Payment Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#payment-element) | Let customers select a payment method and enter payment details for your standard checkout flow. | Embed it inline to keep payment fields on your checkout screen, or present it as a sheet from a payment method selection control to keep the screen compact. Display the selected payment option from the Session, then use your own **Pay** button to [confirm the Session](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#confirm-session). |

### Want access to Mobile Checkout Elements?

Mobile Checkout Elements is in private preview. Share your email address to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page" \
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

View your [payment methods settings](https://dashboard.stripe.com/settings/payment_methods) and enable the payment methods you want to support. You need at least one payment method enabled to create a *Checkout Session* (A Checkout Session represents your customer's session as they pay for one-time purchases or subscriptions through Checkout. After a successful payment, the Checkout Session contains a reference to the Customer, and either the successful PaymentIntent or an active Subscription).

By default, Stripe enables cards and other common payment methods that can help you reach more customers, but we recommend turning on additional payment methods that are relevant for your business and customers. See [Payment method support](https://docs.stripe.com/payments/payment-methods/payment-method-support.md) for product and payment method support, and our [pricing page](https://stripe.com/pricing/local-payment-methods) for fees.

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

The following example sets [customer_email](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer_email) for a customer whose email you already have on file. If you need to collect or edit an email, follow [Provide the customer email](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#collect-email) to configure the Session for your scenario.

This example doesn’t collect a shipping address. To collect one, also set `shipping_address_collection` as shown in [Add the Shipping Address Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#shipping-address).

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

## Optional: Save payment methods [Server-side]

To save payment methods, associate the Checkout Session with a *Customer* (Customer objects and some v2 Account objects represent customers of your business. They let you reuse payment methods and track multiple payments). When creating the Session, pass an existing Customer ID in the [customer](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer) parameter. Alternatively, set [customer_creation](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer_creation) to `always` and save the Customer ID returned on the [completed Session](https://docs.stripe.com/api/checkout/sessions/object.md#checkout_session_object-customer).

Next, choose whether saving payment methods is optional or required in your checkout flow. Add the following parameters when creating the Checkout Session. If you use an existing `Customer`, replace `customer_email` with `customer`.

### Let the customer choose

To let customers choose whether to save their payment method for future checkouts, enable [payment_method_save](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-saved_payment_method_options-payment_method_save):

```javascript
const session = await stripe.checkout.sessions.create({
  ui_mode: 'mobile_elements',
  customer: '{{CUSTOMER_ID}}',
  saved_payment_method_options: {
    payment_method_save: 'enabled',
  },
  // Include your line items and other Checkout Session configuration.
});
```

The Payment Element displays a **Save payment details for future purchases** checkbox. If the customer selects it, Stripe saves the payment method with [allow_redisplay](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-allow_redisplay) set to `always`. To display the saved payment method by default in a later Checkout Session, pass the same Customer ID.

### Save unconditionally

To save payment methods without offering customers a choice at checkout, set [payment_settings.setup_future_usage](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-payment_settings-setup_future_usage):

```javascript
const session = await stripe.checkout.sessions.create({
  ui_mode: 'mobile_elements',
  customer: '{{CUSTOMER_ID}}',
  payment_settings: {
    setup_future_usage: 'off_session',
  },
  // Include your line items and other Checkout Session configuration.
});
```

This saves payment methods without offering customers a choice and limits available payment methods to those that support `setup_future_usage`. To save only specific payment method types, set [setup_future_usage](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-payment_method_options-card-setup_future_usage) for each type instead:

```javascript
const session = await stripe.checkout.sessions.create({
  ui_mode: 'mobile_elements',
  customer: '{{CUSTOMER_ID}}',
  payment_method_options: {
    card: {
      setup_future_usage: 'off_session',
    },
  },
  // Include your line items and other Checkout Session configuration.
});
```

When you save a new payment method this way, Stripe sets [allow_redisplay](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-allow_redisplay) to `limited` on the saved `PaymentMethod`. By default, Checkout displays only payment methods with `allow_redisplay` set to `always`. To display a payment method saved with `limited` in a later Checkout Session, pass the same Customer ID and include both `always` and `limited` in [allow_redisplay_filters](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-saved_payment_method_options-allow_redisplay_filters):

```javascript
const session = await stripe.checkout.sessions.create({
  ui_mode: 'mobile_elements',
  customer: '{{CUSTOMER_ID}}',
  saved_payment_method_options: {
    allow_redisplay_filters: ['always', 'limited'],
  },
  // Include your line items and other Checkout Session configuration.
});
```

## Handle errors 

If initialization, a Checkout Session update, or payment confirmation fails, show `error.localizedDescription` to the customer. For express payments, show the error from the `.failed` result in the Express Checkout Element’s completion handler.

In the examples, `showError` represents how your app shows the message, such as in an alert or as inline text.

## Configure the controller [Client-side]

Configure each Element that you use, then initialize the `CheckoutElementsController` with those configurations.

#### UIKit

```swift
@MainActor
final class CheckoutViewController: UIViewController {
    let checkout: CheckoutElementsController

    init(checkout: CheckoutElementsController) {
        self.checkout = checkout
        super.init(nibName: nil, bundle: nil)
    }

    required init?(coder: NSCoder) {
        fatalError("init(coder:) has not been implemented")
    }

    static func create(
        clientSecret: String,
        onExpressCheckoutResult: @escaping (CheckoutElementsController.ConfirmResult) -> Void
    ) async throws -> CheckoutViewController {
        var configuration = CheckoutElementsController.Configuration(
            clientSecret: clientSecret,
            returnURL: "my-app://stripe-redirect"
        )
        // Add the configuration for each Element as shown in its section.

        let checkout = try await CheckoutElementsController(configuration: configuration)
        return CheckoutViewController(checkout: checkout)
    }
}

// In the view controller that starts checkout:
Task {
    do {
        let checkoutViewController = try await CheckoutViewController.create(
            clientSecret: clientSecret,
            onExpressCheckoutResult: handleCheckoutResult
        )
        present(checkoutViewController, animated: true)
    } catch {
        showError(error.localizedDescription)
    }
}
```

#### SwiftUI

Load the controller before you display your checkout content. Observe the controller in the view that renders the checkout.

Retain the same controller across navigation to preserve the payment selection and shipping address. If navigation removes `CheckoutContainer`, keep the controller in a parent view or model. For a new checkout, create a new Session and controller.

```swift
struct CheckoutContainer: View {
    let clientSecret: String
    let onExpressCheckoutResult: (CheckoutElementsController.ConfirmResult) -> Void

    @State private var checkout: CheckoutElementsController?
    @State private var loadError: Error?

    var body: some View {
        Group {
            if let checkout {
                CheckoutView(checkout: checkout)
            } else if let loadError {
                Text(loadError.localizedDescription)
            } else {
                ProgressView()
            }
        }
        .task {
            guard checkout == nil else {
                return
            }

            do {
                var configuration = CheckoutElementsController.Configuration(
                    clientSecret: clientSecret,
                    returnURL: "my-app://stripe-redirect"
                )
                // Add the configuration for each Element as shown in its section.

                checkout = try await CheckoutElementsController(configuration: configuration)
            } catch {
                loadError = error
            }
        }
    }
}
```

> Configuring the Currency Selector Element doesn’t guarantee that Adaptive Pricing is available for a Session.

## Optional: Configure Apple Pay for Checkout Elements [Client-side]

To enable Apple Pay, [configure your app for Apple Pay](https://docs.stripe.com/apple-pay.md?platform=ios#setup) and set `configuration.applePayMerchantId` before initializing the controller in [Configure the controller](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-checkout). Replace `merchant.com.example` with your Apple merchant identifier:

```swift
configuration.applePayMerchantId = "merchant.com.example"
```

This enables Apple Pay for both the Express Checkout Element and Payment Element.

## Provide the customer email [Server-side] [Client-side]

A Checkout Session requires a valid customer email before confirmation. Stripe uses this email for fraud prevention, to recognize returning Link customers, and to send receipts if you enable them. This checkout email is separate from a payment method’s billing email.

Choose the approach that matches your app:

### If you already have an email

If you always have an email on file and don’t need customers to edit it during checkout, set [customer_email](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer_email) when you create the Checkout Session, or pass [customer](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer) with a `Customer` that has an email. You don’t need an email field in your checkout UI.

An email provided through `customer_email` or `Customer.email` is immutable in the client SDK. Don’t set `defaults.email` or call `updateEmail` for that Session. Attempting to override a server-provided email returns an error.

### If you need to collect or edit an email

If you don’t always have an email, collect it with your own UI. Use this approach if you already have an email but want customers to be able to edit it during checkout.

Don’t set `customer_email` or pass a `Customer` that already has an email. If you have an initial email, set it in the Checkout configuration defaults before initialization:

```swift
configuration.defaults.email = customerEmail
```

Prefill the email field with that value. Call `updateEmail` when the customer enters or changes their email address. If the update fails, show the error to the customer as described in [Handle errors](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#handle-errors). Provide a valid email address before confirming the Checkout Session. If you omit it, confirmation fails.

## Render the order summary [Client-side]

Treat the `CheckoutElementsController`’s session as the source of truth for your checkout UI. Render line items, discounts, tax, shipping, and totals using it. Observe session changes so your UI updates after a customer applies a promotion code, changes an address, selects a currency, or makes other changes, as well as after your app makes changes.

Observe the controller so your UI updates when `session` or `isUpdating` changes. Disable controls that mutate or confirm the checkout while `isUpdating` is true.

#### UIKit

Subscribe to the controller’s published state and update your views with the latest session.

```swift
override func viewDidLoad() {
    super.viewDidLoad()

    checkout.$session
        .receive(on: DispatchQueue.main)
        .sink { [weak self] session in
            self?.totalLabel.text = "Total \(session.totals.total.amount)"
            self?.updatePayButton()
        }
        .store(in: &cancellables)

    checkout.$isUpdating
        .receive(on: DispatchQueue.main)
        .sink { [weak self] _ in
            self?.updatePayButton()
        }
        .store(in: &cancellables)
}

// Set to true if you set shipping_address_collection on the Checkout Session.
let collectsShippingAddress = false

func updatePayButton() {
    payButton.isEnabled =
        !checkout.isUpdating
        && checkout.session.paymentOption != nil
        && (!collectsShippingAddress || checkout.session.shippingAddress != nil)
}
```

#### SwiftUI

```swift
struct CheckoutView: View {
    @ObservedObject var checkout: CheckoutElementsController

    var body: some View {
        VStack {
            Text("Total \(checkout.session.totals.total.amount)")
        }
    }
}
```

## Optional: Add the Currency Selector Element [Client-side]

Add the Currency Selector Element near your order total. It updates the Checkout Session when the customer selects a currency.

The Currency Selector Element displays only when Adaptive Pricing is available. Enable Adaptive Pricing in your [Payments settings](https://dashboard.stripe.com/settings/adaptive-pricing) in the Dashboard, or set [adaptive_pricing.enabled](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-adaptive_pricing-enabled) to `true` on your server when you create the Checkout Session.

Before initializing `CheckoutElementsController`, add the Currency Selector Element configuration as described in [Configure the controller](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-checkout):

```swift
configuration.currencySelectorElement = CurrencySelectorElement.Configuration()
```

Then get the Element from the initialized controller.

#### UIKit

```swift
func addCurrencySelector() {
    guard let currencySelector = checkout.getCurrencySelectorElement() else {
        return
    }

    currencySelector.uiView.translatesAutoresizingMaskIntoConstraints = false
    contentStackView.addArrangedSubview(currencySelector.uiView)
}
```

After you configure the Element, `getCurrencySelectorElement()` returns `nil` if Adaptive Pricing isn’t available. Don’t reserve layout space for the Element in that case. If the method returns an Element, the same UIKit view remains available for the duration of the Checkout Session.

#### SwiftUI

```swift
struct CheckoutView: View {
    @ObservedObject var checkout: CheckoutElementsController

    var body: some View {
        ...
        if let currencySelector = checkout.getCurrencySelectorElement() {
            currencySelector.view
        }
    }
}
```

After you configure the Element, `getCurrencySelectorElement()` returns `nil` if Adaptive Pricing isn’t available. Don’t reserve layout space for the Element in that case. If the method returns an Element, the same SwiftUI view remains available for the duration of the Checkout Session.

## Optional: Add the Express Checkout Element [Client-side]

The Express Checkout Element displays express payment buttons for Apple Pay and Link.

Add it before the standard payment options. It confirms the [Session](https://docs.stripe.com/api/checkout/sessions/object.md) after the customer completes a wallet payment.

After the Checkout Session loads, the Element determines which buttons to display based on the customer’s device, wallet setup, your payment method settings, and the Element configuration.

### Configure the Element

Before initializing `CheckoutElementsController`, add the Express Checkout Element to the same configuration as your Payment Element and other checkout settings, as described in [Configure the controller](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-checkout). Provide a completion handler for wallet confirmation results.

```swift
configuration.expressCheckoutElement = ExpressCheckoutElement.Configuration(
    completion: onExpressCheckoutResult
)
```

Link is enabled by default when available; set `linkConfiguration.display` to `.never` to hide it.

### Display the Element

Get the configured Element from the controller and add its view to your checkout.

#### UIKit

```swift
func addExpressCheckout() {
    let expressCheckoutView = checkout.getExpressCheckoutElement().uiView
    expressCheckoutView.translatesAutoresizingMaskIntoConstraints = false
    contentStackView.addArrangedSubview(expressCheckoutView)
}
```

#### SwiftUI

```swift
struct CheckoutView: View {
    @ObservedObject var checkout: CheckoutElementsController

    var body: some View {
        ScrollView {
            VStack {
                checkout.getExpressCheckoutElement().view
                checkout.getPaymentElement().view
            }
        }
    }
}
```

The Express Checkout Element renders no content when no express payment methods are eligible. Keep the Payment Element available as another way to pay. For custom labels or separators, [observe availability](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md?platform=ios#observe-availability).

For eligibility rules, see [Enable payment methods](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md?platform=ios#enable-payment-methods). For customization options, see [Customize the buttons](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md?platform=ios#customize-buttons).

### Handle confirmation results

The Element calls the `completion` closure passed to `ExpressCheckoutElement.Configuration` after confirmation finishes. Handle `.completed`, `.canceled`, and `.failed` in that closure without calling `checkout.confirm()`. Keep your **Pay** action and its result handler for the Payment Element, as shown in [Confirm the Session](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#confirm-session).

## Optional: Add the Shipping Address Element [Client-side]

If you ship physical goods, use the Shipping Address Element to collect a delivery address. If you don’t need a shipping address, skip this section.

Present the Shipping Address Element when the customer adds or edits a delivery address. After the customer saves an address, the Element updates the Checkout Session and dismisses.

Read the updated shipping address, tax, and totals from the `CheckoutElementsController.session`.

On your server, set [shipping_address_collection.allowed_countries](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-shipping_address_collection-allowed_countries) to the countries that you ship to when you [create the Checkout Session](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#create-checkout-session):

```javascript
const session = await stripe.checkout.sessions.create({
  ui_mode: 'mobile_elements',
  shipping_address_collection: {
    allowed_countries: ['US', 'CA'],
  },
  // Other parameters from Create a Checkout Session.
});
```

When you set `shipping_address_collection`, the customer must provide a shipping address before they can pay. Also set `collectsShippingAddress` to `true` in the [Pay button example](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#confirm-session) so that **Pay** stays disabled until the customer adds a shipping address.

Before initializing `CheckoutElementsController`, add the Shipping Address Element configuration as described in [Configure the controller](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-checkout):

```swift
configuration.shippingAddressElement = ShippingAddressElement.Configuration()
```

Then get and present the Element from the initialized controller.

#### UIKit

```swift
@objc func didSelectShippingAddress() {
    Task {
        await checkout.getShippingAddressElement().present(from: self)
        // Perform any actions after the Shipping Address Element dismisses.
    }
}
```

#### SwiftUI

```swift
Button("Add shipping address") {
    Task {
        await checkout.getShippingAddressElement().present()
        // Perform any actions after the Shipping Address Element dismisses.
    }
}
```

## Add the Payment Element [Client-side]

Use the Payment Element to collect a payment method in either of these styles:

- **In a sheet**: Display the selected payment method or a prompt to add one in your checkout. When the customer taps it, open a sheet to collect payment details.
- **In a view**: Display the Payment Element inline in your checkout, alongside your order summary and other Elements.

Both styles use the same Payment Element configuration and update the Session’s selected payment method.

Before initializing `CheckoutElementsController`, add the Payment Element configuration as described in [Configure the controller](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-checkout):

```swift
configuration.paymentElement = PaymentElement.Configuration()
```

Then get the Element from the initialized controller.

### Collect a payment method in a sheet 

Display a button showing the customer’s selected payment method or a prompt to add one. When the customer taps the button, present the Payment Element in a sheet.

Read the selected payment method from the Session, and observe Session changes to keep the button current. Display its `label` and optional `sublabel` so customers can identify the payment method.

Call `present` when the customer taps the payment method button. The async call returns when the sheet dismisses.

#### UIKit

```swift
override func viewDidLoad() {
    super.viewDidLoad()

    checkout.$session
        .receive(on: DispatchQueue.main)
        .sink { [weak self] _ in
            self?.updatePaymentMethodButton()
        }
        .store(in: &cancellables)

    checkout.$isUpdating
        .receive(on: DispatchQueue.main)
        .sink { [weak self] _ in
            self?.updatePaymentMethodButton()
        }
        .store(in: &cancellables)
}

func updatePaymentMethodButton() {
    let title = checkout.session.paymentOption.map {
        [$0.label, $0.sublabel].compactMap { $0 }.joined(separator: "\n")
    } ?? "Select payment method"

    paymentMethodButton.setTitle(title, for: .normal)
    paymentMethodButton.titleLabel?.numberOfLines = 2
    paymentMethodButton.isEnabled = !checkout.isUpdating
}

@objc func didSelectPaymentMethod() {
    Task {
        await checkout.getPaymentElement().present(from: self)
    }
}
```

#### SwiftUI

Observe the controller in your checkout view so the button updates with the selected payment option:

```swift
struct CheckoutView: View {
    @ObservedObject var checkout: CheckoutElementsController

    var body: some View {
        Button {
            Task {
                await checkout.getPaymentElement().present()
            }
        } label: {
            if let paymentOption = checkout.session.paymentOption {
                VStack(alignment: .leading, spacing: 2) {
                    Text(paymentOption.label)
                    if let sublabel = paymentOption.sublabel {
                        Text(sublabel)
                            .foregroundColor(.secondary)
                    }
                }
            } else {
                Text("Select payment method")
            }
        }
        .disabled(checkout.isUpdating)
    }
}
```

### Collect a payment method in a view 

Add the Payment Element to a scrollable view in your checkout. It manages payment method selection, updates the Checkout Session, and resizes as its content changes.

#### UIKit

To embed the Element, add its `uiView` to a scrollable container and respond to height changes.

```swift
func addPaymentElement() {
    let paymentElementView = checkout.getPaymentElement().uiView
    paymentElementView.delegate = self
    paymentElementView.translatesAutoresizingMaskIntoConstraints = false
    contentStackView.addArrangedSubview(paymentElementView)
}
```

```swift
extension CheckoutViewController: PaymentElementViewDelegate {
    func paymentElementViewDidUpdateHeight(
        paymentElementView: PaymentElementUIView
    ) {
        paymentElementView.invalidateIntrinsicContentSize()
        view.layoutIfNeeded()
    }
}
```

#### SwiftUI

```swift
struct CheckoutView: View {
    @ObservedObject var checkout: CheckoutElementsController

    var body: some View {
        ScrollView {
            VStack {
                checkout.getPaymentElement().view
            }
        }
    }
}
```

## Optional: Hide wallets in the Payment Element [Client-side]

Apply these display settings in the [configuration step](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-checkout), preserving any appearance settings and other options you’ve already configured.

Set the display options before initializing `CheckoutElementsController`.

Apple Pay and Link display in the Payment Element when available. Set a wallet’s `display` to `.never` to hide it from the Payment Element without changing its display in the Express Checkout Element:

```swift
var paymentElement = PaymentElement.Configuration()
paymentElement.applePayConfiguration.display = .never
paymentElement.linkConfiguration = .init(display: .never)
configuration.paymentElement = paymentElement
```

To hide the Link button only when the user is not already registered with Link, set `linkConfiguration.display` to `.walletButtonHidden` instead of `.never`.

## Confirm the Session [Client-side]

Add a **Pay** button to your UI. When the customer taps **Pay**, call `confirm` to confirm the Checkout Session, then handle the result. Keep it disabled while the controller is updating, no payment option is selected, or there is other incomplete data (such as shipping address).

#### UIKit

```swift

@objc func didSelectPay() {
    Task {
        let result = await checkout.confirm(from: self)
        handleCheckoutResult(result)
    }
}

func handleCheckoutResult(_ result: CheckoutElementsController.ConfirmResult) {
    switch result {
    case .completed(let paymentStatus):
        // Show an order confirmation. Fulfill from a webhook on your server.
        showOrderConfirmation(paymentStatus: paymentStatus)
    case .canceled:
        // Restore the checkout UI.
        break
    case .failed(let error):
        showError(error.localizedDescription)
    }
}
```

#### SwiftUI

```swift
// Set to true if you set shipping_address_collection on the Checkout Session.
let collectsShippingAddress = false

Button("Pay") {
    Task {
        let result = await checkout.confirm()
        handleCheckoutResult(result)
    }
}
.disabled(
    checkout.isUpdating
        || checkout.session.paymentOption == nil
        || (collectsShippingAddress && checkout.session.shippingAddress == nil)
)

func handleCheckoutResult(_ result: CheckoutElementsController.ConfirmResult) {
    switch result {
    case .completed(let paymentStatus):
        // Show an order confirmation. Fulfill from a webhook on your server.
        showOrderConfirmation(paymentStatus: paymentStatus)
    case .canceled:
        // Restore the checkout UI.
        break
    case .failed(let error):
        showError(error.localizedDescription)
    }
}
```

## Fulfill the order [Server-side]

Follow the [mobile Checkout fulfillment guide](https://docs.stripe.com/payments/mobile/checkout-sessions/fulfillment.md) to fulfill orders on your server. Check the Session’s payment status before fulfillment and make fulfillment safe to run multiple times. For delayed payment methods, wait for payment success before fulfilling.

Verify webhook signatures to confirm that events came from Stripe. See [verify webhook signatures](https://docs.stripe.com/events/manage-webhook-endpoints.md#signature-errors).

## Test the integration

#### Cards

| Card number         | Scenario                                                                                                                                                                                                                                                                                      | How to test                                                                                           |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| 4242424242424242    | The card payment succeeds and doesn’t require authentication.                                                                                                                                                                                                                                 | Fill out the credit card form using the credit card number with any expiration, CVC, and postal code. |
| 4000002500003155    | The card payment requires *authentication* (Strong Customer Authentication (SCA) is a regulatory requirement in effect as of September 14, 2019, that impacts many European online payments. It requires customers to use two-factor authentication like 3D Secure to verify their purchase). | Fill out the credit card form using the credit card number with any expiration, CVC, and postal code. |
| 4000000000009995    | The card is declined with a decline code like `insufficient_funds`.                                                                                                                                                                                                                           | Fill out the credit card form using the credit card number with any expiration, CVC, and postal code. |
| 6205500000000000004 | The UnionPay card has a variable length of 13-19 digits.                                                                                                                                                                                                                                      | Fill out the credit card form using the credit card number with any expiration, CVC, and postal code. |

#### Bank redirects

| Payment method    | Scenario                                                                                                                                                                                        | How to test                                                                                                                                              |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Bancontact, iDEAL | Your customer fails to authenticate on the redirect page for a redirect-based and immediate notification payment method.                                                                        | Choose any redirect-based payment method, fill out the required details, and confirm the payment. Then click **Fail test payment** on the redirect page. |
| Pay by Bank       | Your customer successfully pays with a redirect-based and [delayed notification](https://docs.stripe.com/payments/payment-methods.md#payment-notification) payment method.                      | Choose the payment method, fill out the required details, and confirm the payment. Then click **Complete test payment** on the redirect page.            |
| Pay by Bank       | Your customer fails to authenticate on the redirect page for a redirect-based and delayed notification payment method.                                                                          | Choose the payment method, fill out the required details, and confirm the payment. Then click **Fail test payment** on the redirect page.                |
| BLIK              | BLIK payments fail in a variety of ways—immediate failures (for example, the code is expired or invalid), delayed errors (the bank declines) or timeouts (the customer didn’t respond in time). | Use email patterns to [simulate the different failures.](https://docs.stripe.com/payments/blik/accept-a-payment.md#simulate-failures)                    |

#### Bank debits

| Payment method    | Scenario                                                                                          | How to test                                                                                                                                                                                       |
| ----------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| SEPA Direct Debit | Your customer successfully pays with SEPA Direct Debit.                                           | Fill out the form using the account number `AT321904300235473204`. The confirmed PaymentIntent initially transitions to processing, then transitions to the succeeded status three minutes later. |
| SEPA Direct Debit | Your customer’s payment intent status transitions from `processing` to `requires_payment_method`. | Fill out the form using the account number `AT861904300235473202`.                                                                                                                                |

See [Testing](https://docs.stripe.com/testing.md) for additional information to test your integration.

## Optional: Handle user logout [Client-side]

Mobile Checkout Elements store information locally to remember whether a customer has used Link in your app. If your app supports customer accounts, clear this stored authentication state when the customer logs out.

Call `CheckoutElementsController.clearLocalCustomerData()` as part of your app’s logout logic.

```swift
import UIKit
@_spi(InternalOnlyAPI) import StripePaymentSheet

class MyViewController: UIViewController {
    @objc
    func didTapLogoutButton() {
        CheckoutElementsController.clearLocalCustomerData()
        // Other logout logic required by your app.
    }
}
```

