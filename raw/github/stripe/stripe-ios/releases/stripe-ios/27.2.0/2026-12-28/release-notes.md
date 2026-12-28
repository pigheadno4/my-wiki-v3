## 27.2.0 2026-12-19
### StripeConnect
* [Fixed] Fixed an issue where scrolling a screen could open a dialog from an inline component, such as the notification banner, when the scroll started on one of its buttons or rows.

### PaymentSheet
* [Fixed] Fixed an issue where default billing details weren't attached to Link payment methods when `attachDefaultsToPaymentMethod` is enabled.

### Identity
* [Added] Document capture in StripeIdentity now shows a "Having trouble?" link that lets users switch between automatic and manual capture, or upload a photo of their ID.
* [Changed] Compressed the StripeIdentity selfie confirmation sound. This makes the bundled resources about 260 KB smaller.
* [Fixed] Fixed an issue where the selfie capture confirmation sound could cause the app to hang. ([#7737](https://github.com/stripe/stripe-ios/issues/7737))

