See our [migration guide](https://github.com/stripe/stripe-react-native/blob/master/MIGRATING.md) to migrate the breaking changes in 0.86.

**Breaking changes**

* [Changed] Minimum supported React Native version is now 0.87 (previously 0.75).
* [Changed] Minimum supported Expo SDK is now 58.
* [Changed] `PaymentSheet.PaymentMode.captureMethod` is now required. If you previously did not set `captureMethod`, use the same value set on during `PaymentIntent` creation on your backend.
* [Changed] `IntentConfiguration.mode` now requires an explicit `type` (`'payment'` or `'setup'`). Previously the mode was inferred from whether `amount` was present.
* [Removed] `AddressSheetProps.googlePlacesApiKey`, deprecated in 0.83.0. Address autocomplete no longer requires a Google Places API key.
* [Changed] Updated Stripe iOS SDK from 26.16.1 to 27.0.0. See the [stripe-ios 27.0.0 changelog](https://github.com/stripe/stripe-ios/releases/tag/27.0.0) and [MIGRATING.md](https://github.com/stripe/stripe-ios/blob/master/MIGRATING.md).
* [Changed] Updated Stripe Android SDK from 23.26.0 to 24.0.0. See the [stripe-android 24.0.0 changelog](https://github.com/stripe/stripe-android/releases/tag/v24.0.0) and [MIGRATING.md](https://github.com/stripe/stripe-android/blob/master/MIGRATING.md).
* [Changed] iOS: Apps that include Onramp (the `stripe-react-native/Onramp` pod or the Expo `includeOnramp` option) now require Xcode 26.4 or later. `pod install` now enables the `Identity` package trait on the Stripe iOS Swift package, which StripeCryptoOnramp requires as of stripe-ios 27.0.0.
* [Changed] Android: `minSdkVersion` is now 24 (previously 23) and `compileSdkVersion` must be 37 or higher (previously 36).
* [Changed] The native SDKs now use Stripe API version `2026-09-30.endive` instead of `2020-08-27`. Your server can keep using its current API version.

**Features**

* [Added] Added `allowedPaymentMethodTypes` and `excludedPaymentMethodTypes` to `IntentConfiguration`. If your server creates the PaymentIntent or SetupIntent with `allowed_payment_method_types` or `excluded_payment_method_types`, set the matching property to the same list.

**Fixes**

* [Fixed] iOS: Connect now blocks top-frame WebView navigation away from the hosted Connect page for every navigation type (previously only navigation triggered by a click was blocked), and routes it to the system browser instead.
* [Fixed] Connect popups (e.g. links that open a new window) now open in the system browser on both platforms. Previously they were silently dropped on Android.
* [Fixed] Connect now opens only `https:` links (in the system browser), `mailto:` and `tel:` links (handed to the OS), and Stripe's CSV export storage (share sheet). Links with other schemes, including custom app schemes and `http:`, are no longer opened. On Android, Connect hosts must now also be served over https.
* [Fixed] Connect: hardened validation of messages received from embedded component WebViews.
* [Fixed] Android: Connect now loads the hosted Connect page only at its configured URL.
* [Fixed] Connect now delivers responses only to the hosted Connect page instance that requested them.