# 6.1.0 2026-11-30

### New
* Tap to Pay: Added support for operating [offline](https://docs.stripe.com/terminal/features/operate-offline/overview) with simulated Tap to Pay readers, so you can test offline payment flows without a physical device. Offline mode for Tap to Pay on iPhone is currently in private preview.
  * To request access to this feature, please contact [Stripe Support](https://support.stripe.com/).

### Updates
* Tap to Pay: Simulated Tap to Pay readers on iOS Simulator devices now enforce the same iOS 16.7 minimum as physical iPhone devices.

### Fixes
* Fixed an issue where offline payments collected with simulated smart readers failed to forward to Stripe.
