
* PayPal
  * Add `PayPalLauncher(ActivityResultRegistry, String)` constructor with a `resultKey` parameter, allowing the Auth Tab result to be delivered after the Activity is recreated
* Venmo
  * Add `VenmoLauncher(ActivityResultRegistry, String)` constructor with a `resultKey` parameter, allowing the Auth Tab result to be delivered after the Activity is recreated
* UIComponents
    * Fix Compose `PayPalButton`, `PayLaterButton`, and `VenmoButton` not returning a result when the Activity is recreated while the browser is open
    * Fix `VenmoButton` not re-enabling after failure in `createPaymentAuthRequest`, `venmoLauncher.launch()`, or when the hosting Activity is null
    * Fix `PayPalButton` returning a cancel instead of a result when the Activity is recreated while the browser is open
    * Fix XML `VenmoButton` returning a cancel instead of a result when the Activity is recreated while the browser is open
    * Fix `PayPalButton` and compose `PayPalButton` stuck in loading on failed auth request
    * Change `PayPalButton` to re-renable only after tokenization is complete
    * Add `PayLaterButton` and compose support to generate a PayPal-PayLater branded button for launching the PayLater flow
* BraintreeCore
    * Update Browser Switch version to 3.7.0

