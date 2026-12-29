### Mobile Checkout Elements (private preview)
* [ADDED] `discount` to `CheckoutElementsController.Session.OrderSummaryItem.OneTimePrice.Item.AmountDetails`, the discount amount applied to each order summary item.

### PaymentSheet
* [Changed] When the last text field of a form is focused, the sheet now scrolls so the primary button isn't hidden behind the keyboard.
* [FIXED] Fixed a crash when entering more digits than the remaining verification-code fields could hold.
* [FIXED] Fixed an issue where default billing details weren't attached to Link payment methods when `attachDefaultsToPaymentMethod` is enabled.

### Identity
* [ADDED] Document capture in Stripe Identity now shows a "Having trouble?" link that lets users switch between automatic and manual capture, or upload a photo of their ID.

### Payments
* [CHANGED] On Android 11 and later, PayPay redirects now open in the PayPay app when it is installed and the SDK's default return URL is used, falling back to the browser otherwise.

See the [changelog](https://github.com/stripe/stripe-android/blob/v24.3.0/CHANGELOG.md) for more details.