### Mobile Checkout Elements (private preview)
* [FIXED] Fixed confirmation failures in the Google Pay sheet which could occur when automatic tax was enabled

### PaymentSheet
* [CHANGED] Added `@CheckResult` to `configure` on `EmbeddedPaymentElement`, `LinkController`, and `CheckoutElementsController` so Android lint flags ignored configuration results, helping detect unhandled configuration failures.
* [FIXED] Address dropdowns for state, province, and country now support Android autofill services that look for text fields.
* [ADDED] `allowedPaymentMethodTypes` and `excludedPaymentMethodTypes` to `CustomerSheet.IntentConfiguration.Builder`.
* [FIXED] Fixed an issue where clearing a field prefilled from `defaultBillingDetails` still attached the default value, and kept the payment button enabled for required fields, when `billingDetailsCollectionConfiguration.attachDefaultsToPaymentMethod` is `true`.
* [Changed] Updated the ShopeePay icon and display name to "ShopeePay / SPayLater".
* [FIXED] Fixed an issue where `PaymentSheet.FlowController` could keep a previous customer's Link sign-in and Link payment option when it was configured after `PaymentSheet.resetCustomer()` was called or for a different customer.

See the [changelog](https://github.com/stripe/stripe-android/blob/v24.1.0/CHANGELOG.md) for more details.