### Connect
* [CHANGED] The notification banner embedded component is now generally available. Removed the `@PrivatePreviewConnectSDK` annotations from `EmbeddedComponentManager.createNotificationBannerView`, `NotificationBannerProps`, and `NotificationBannerListener`.

### Financial Connections
* [FIXED] Fixed an issue where the institution picker did not offer manual bank account entry when a search returned no results or failed.

### PaymentSheet
* [FIXED] Fixed a crash that could occur in `EmbeddedPaymentElement` when its parent measured its intrinsic height.
* [Changed] Updated the GoPay icon to the latest branding.
* [Changed] The card form shows “Rescan card” after a successful card scan.

### Financial Connections
* [ADDED] Support for instant micro-deposit verification of manually entered US bank accounts. When enabled for a session, customers can verify their bank account without leaving the flow by entering the amounts of two micro-deposits sent over instant rails.

### Payments
* [FIXED] Fixed a crash when a result from a Stripe screen, such as `PaymentLauncher`, `PaymentSheet`, or `CustomerSheet`, is delivered after the host activity is restored from saved state. If a `PaymentLauncher` or `CustomerSheet` result still cannot be read, the callback now receives a failure.

See the [changelog](https://github.com/stripe/stripe-android/blob/v24.2.0/CHANGELOG.md) for more details.