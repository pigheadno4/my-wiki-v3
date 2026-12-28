## 27.1.0 2026-12-14
### StripeConnect
* [Changed] `NotificationBannerViewController`, `NotificationBannerViewControllerDelegate`, and `EmbeddedComponentManager.createNotificationBannerViewController(collectionOptions:)` are now part of the public API and no longer require `@_spi(PrivatePreviewConnect)` to access.

### PaymentSheet
* [Changed] Updated the ShopeePay icon and display name to "ShopeePay / SPayLater".
* [Fixed] Fixed an issue that could leave the screen dimmed when a customer tried to add a bank account with no available funding sources.

### Payments
* [Fixed] Improved validation of challenge responses in the native 3D Secure 2 flow.

