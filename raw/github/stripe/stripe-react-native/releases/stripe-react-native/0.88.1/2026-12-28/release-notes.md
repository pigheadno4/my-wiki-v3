**Fixes**

* [Fixed] iOS: Scrolling a screen no longer opens a dialog from an inline Connect component, such as `ConnectNotificationBanner`, when the scroll starts on one of its buttons or rows.
* [Fixed] Android: `threeDSecureParams.nextButton` customization is now applied to the Next button instead of the Select button.
* [Fixed] iOS: `defaultBillingDetails.address` is no longer dropped in PaymentSheet, EmbeddedPaymentElement, and CustomerSheet when one of its fields is `null`. Onramp's `presentKycInfoVerification` also accepts an address with `null` fields instead of returning an error.