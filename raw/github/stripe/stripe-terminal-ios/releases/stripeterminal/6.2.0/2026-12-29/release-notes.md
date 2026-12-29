### New
* Added support for specifying line items in `SCPAmountDetailsParameters` when creating a PaymentIntent.
  * Read line items from `SCPPaymentIntent.amountDetails.lineItems` in the response from `createPaymentIntent` or `retrievePaymentIntent`.
* Preview: Surcharging - Added support for simulating surcharge consent and renamed the surcharge configuration APIs.
  * Added `SCPSimulatorConfiguration.simulatedSurchargeConsentResult` to simulate the cardholder accepting, declining, or timing out on [simulated readers](https://docs.stripe.com/terminal/references/testing?terminal-sdk-platform=ios#simulated-reader).
  * Renamed `surchargeConsent` to `consent` on `SCPSurchargeConfiguration`, `setSurchargeConsent:` to `setConsent:` on `SCPSurchargeConfigurationBuilder`, and `setSurchargeConfiguration:` to `setSurcharge:` on `SCPConfirmPaymentIntentConfigurationBuilder`. The previous names are deprecated.
  * **Breaking:** `SCPSurchargeConfigurationBuilder.build` returns `SCPErrorInvalidRequiredParameter` when `amount` is missing or zero.
  * **Breaking:** `collectPaymentMethod` returns `SCPErrorInvalidRequiredParameter` when `surchargeNotice` is longer than 94 characters, and so does `SCPSurchargeConsentBuilder.build` when `notice` is longer than 220 characters.
  * To request access to this feature, please contact [Stripe Support](https://support.stripe.com/).
* Preview: Alipay+ - Added support for Alipay+ payments on smart readers. This feature is currently in private preview.
  * To request access to this feature, please contact [Stripe Support](https://support.stripe.com/).
* Preview: Money services - Added `SCPPaymentDetailsParametersBuilder.setMoneyServices:` for sending account funding and debt repayment details when creating a PaymentIntent.
  * To request access to this feature, please contact [Stripe Support](https://support.stripe.com/).

### Fixes
* Fixed an issue where `collectInputs`, `cancelCollectInputs`, `collectData`, `cancelCollectData`, and `displaySurchargeConsent` could return an invalid server certificate error after you disconnect from one smart reader and connect to another.
* Fixed several issues where an action on one transaction affected another. Canceling an earlier collection's `SCPCancelable`, canceling an intent on another reader, or a failed or late refund confirmation could cancel or clear a different active transaction.
* Fixed issues with reader disconnects. A collected PaymentIntent or SetupIntent stayed active after the reader disconnected, `collectPaymentMethod` reported success when the reader disconnected while the customer was choosing a non-card payment method, and `connectReader` didn't complete when Bluetooth disconnected during a mobile reader connection.
* Fixed retries where a retried mobile reader payment reused a previous tip when tipping was disabled, and where SetupIntent confirmation couldn't be retried after an unknown network outcome.
* Fixed a crash on launch caused by an old offline PaymentIntent that failed to forward and was never confirmed. These records are now deleted from the offline database.
* Tap to Pay: Fixed PIN entry on iOS 18 and later sometimes failing when it started before the card read screen finished closing.
* Tap to Pay: Fixed several offline mode issues. A canceled `collectPaymentMethod` that was retried while the reader was getting ready to operate offline still collected the original amount. The reader stayed offline after the network came back if an offline collection was canceled or failed. An offline payment that started while the reader was trying to reconnect failed even though it was stored for forwarding.
