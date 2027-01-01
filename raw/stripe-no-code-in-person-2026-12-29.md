<!-- Source URL: https://docs.stripe.com/no-code/in-person -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Accept in-person payments without writing code

Use a Stripe Terminal reader or a supported mobile device to accept in-person payments.

Stripe offers three ways to accept in-person payments without writing any code:

- **Standalone mode** (Public preview) lets you process in-person payments with a compatible Stripe Terminal reader. To get started, order a Stripe Terminal reader and [enable standalone mode](https://docs.stripe.com/terminal/payments/ready-made-apps/get-started.md).
- **Stripe Terminal app** (Public preview) lets you accept in-person payments with Tap to Pay on iPhone or Android.
- **Tap to Pay with Stripe Dashboard** lets you process in-person, contactless payments using only your phone. To get started with Tap to Pay, download the Stripe Dashboard mobile app on [iOS](https://apps.apple.com/app/apple-store/id978516833?pt=91215812&ct=stripe-mobile-app-ttp-doc-page&mt=8) or [Android](https://play.google.com/store/apps/details?id=com.stripe.android.dashboard) and log in with your Stripe account.

## Before you begin

Before you start setting up, make sure that you meet the requirements below and operate in a supported country.

If you’re new to Stripe, [set up and activate a new account](https://dashboard.stripe.com/register/).

|  |
|  | **Tap to Pay with Stripe Dashboard** | **Stripe Terminal app** | **Standalone mode** |
| **Good for** | In-person payments without your own mobile application or hardware. | In-person payments with a dedicated Stripe app that offers more Terminal features than the Dashboard app. | In-person payments without building a custom point of sale or using a third-party app. |
| **Pricing** | [Pay-as-you-go for Terminal and Tap to Pay](https://stripe.com/pricing#terminal) | [Pay-as-you-go for Terminal and Tap to Pay](https://stripe.com/pricing#terminal) | [Terminal pricing](https://stripe.com/pricing#terminal) |
| **Supported payment methods** | - Contactless cards (Visa, Mastercard, American Express, Discover) - NFC mobile wallets (Apple Pay, Google Pay, and Samsung Pay) | - Contactless cards (Visa, Mastercard, American Express, Discover, and more) - NFC mobile wallets (Apple Pay, Google Pay, and Samsung Pay) - [Additional payment methods](https://docs.stripe.com/terminal/payments/additional-payment-methods.md) (Affirm, WeChat Pay, and PayNow) | - Cards (Visa, Mastercard, American Express, Discover, and more) - NFC mobile wallets (Apple Pay, Google Pay, and Samsung Pay) - [Additional payment methods](https://docs.stripe.com/terminal/payments/additional-payment-methods.md) (Affirm, WeChat Pay, and PayNow) |
| **To get started** | Use the Stripe Dashboard app in the App Store and Google Play: - [Download the iOS app](https://apps.apple.com/app/apple-store/id978516833) - [Download Android app](https://play.google.com/store/apps/details?id=com.stripe.android.dashboard) | [Download the Stripe Terminal app](https://docs.stripe.com/terminal/payments/ready-made-apps.md) and log in with your Stripe account: - [Download for Android](https://play.google.com/store/apps/details?id=com.stripe.standalonepos.android) - [Download for iPhone](https://apps.apple.com/us/app/stripe-terminal/id6785687390) | Order a compatible Stripe Terminal reader and [enable standalone mode](https://docs.stripe.com/terminal/payments/ready-made-apps/get-started.md). |
| **Requirements** | - [Stripe account](https://docs.stripe.com/get-started/account.md) - Stripe [iOS](https://apps.apple.com/app/apple-store/id978516833?pt=91215812&ct=stripe-mobile-app-ttp-doc-page&mt=8) or [Android](https://play.google.com/store/apps/details?id=com.stripe.android.dashboard) Dashboard app - Location permissions enabled - **iOS:** iPhone XS or later. The device must have a passcode set and be signed into iCloud. Apple’s [Business Register documentation](https://register.apple.com/login?returnTo=/docs-service-api/readme/redirect/tap-to-pay-on-iphone/docs/sdk-and-api-guide#ios-versions-and-deprecation-management) lists supported iOS versions. - **Android:** A [supported Android device](https://docs.stripe.com/terminal/payments/setup-reader/tap-to-pay.md?platform=android#supported-devices) | A supported iPhone or Android device that supports Tap to Pay. | - [Stripe account](https://docs.stripe.com/get-started/account.md) - Compatible Stripe Terminal reader   - [Stripe Reader S700/S710](https://docs.stripe.com/terminal/readers/stripe-reader-s700-s710.md)   - [Verifone V660p](https://docs.stripe.com/terminal/payments/setup-reader/v660p.md) |

The Stripe Dashboard app is available on iOS and Android in all countries where Tap to Pay is [supported](https://docs.stripe.com/terminal/payments/collect-card-payment/supported-card-brands.md).

Standalone mode is available in all countries where Terminal readers are [supported](https://docs.stripe.com/terminal/payments/collect-card-payment/supported-card-brands.md).

#### Tap to Pay with Stripe Dashboard

> #### Enable NFC
> 
> Before accepting Tap to Pay contactless payments, you must enable NFC on your mobile device.

1. Open your Stripe Dashboard mobile app.
2. Tap the add symbol (+ Add icon) from any tab.
3. Select **Charge a card or send an invoice**.
4. Enter the amount to charge.
5. Select **Tap to Pay** as your payment acceptance option.
6. When the Tap to Pay symbol appears, prompt your customer to tap their card to the device by following the instructions on screen.
7. The payment confirmation page signals successful completion of the transaction.

If you can’t accept a Tap to Pay payment in the Dashboard app, you can manually charge a card. Open the Stripe Dashboard app, click the add symbol (+ Add icon) from any tab, and select **Charge a card or send an invoice**. Then, enter your customer’s card information manually.

#### Stripe Terminal app

[Download the Stripe Terminal app](https://docs.stripe.com/terminal/payments/ready-made-apps.md) and log in with your Stripe account. Select the account and location where you want to accept payments, enter an amount, and collect a payment using Tap to Pay on iPhone or Tap to Pay on Android.

#### Standalone mode

Before accepting payments, you must [enable standalone mode](https://docs.stripe.com/terminal/payments/ready-made-apps/get-started.md).

After [enabling standalone mode](https://docs.stripe.com/terminal/payments/ready-made-apps/get-started.md) and rebooting the reader, you’re ready to accept payments.

1. Tap on the splash screen to enter standalone mode.
2. Enter an amount. You can enter a single amount or use the **+** to add multiple amounts. The [minimum and maximum charge amounts](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts) vary by currency and payment method.
3. Collect a payment. Your customer taps, inserts, or swipes their card, taps with their digital wallet, or pays with other [supported payment methods](https://docs.stripe.com/terminal/payments/additional-payment-methods.md).

Review [how to customize standalone mode](https://docs.stripe.com/terminal/payments/ready-made-apps/customization.md).

## Other ways to accept in-person payments 

**Generate a QR code**: Create a [payment link](https://docs.stripe.com/no-code/payment-links.md) and have your customer scan the QR code to pay. You can also [share a payment link](https://docs.stripe.com/payment-links/share.md) through text, email, and other channels.

> #### For developers
> 
> If you want to build an in-person payment solution, see the [Terminal integration guide](https://docs.stripe.com/terminal/designing-integration.md).

## Payment considerations

### Charge limits

The same maximum and minimum charge amounts apply when accepting payments in-person as accepting payments online. For more information on limits, see [Minimum and maximum charge amounts](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts).

### Strong Customer Authentication

Strong Customer Authentication (SCA) is a European regulatory requirement to reduce fraud and make payments more secure. SCA is required for customer-initiated electronic payments within the [European Economic Area (EEA)](https://en.wikipedia.org/wiki/European_Economic_Area). See [Regional Considerations](https://docs.stripe.com/terminal/payments/regional.md?integration-country=BE#strong-customer-authentication) for more detail on how Terminal supports SCA requirements.

## See also

- [Tap to Pay integration guide for app developers](https://docs.stripe.com/terminal/payments/setup-reader/tap-to-pay.md)
