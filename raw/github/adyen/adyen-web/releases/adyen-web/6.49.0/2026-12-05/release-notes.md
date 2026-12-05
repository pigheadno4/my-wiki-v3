## New

- New: In the sessions flow, the Donation component now cancels the donation token when the shopper declines, and calls `onDonationSuccess({ didDonate: false })` once that request completes. (https://github.com/Adyen/adyen-web/pull/4325)

## Improvements

- Improved: Detecting a new configuration failure from SecuredFields and generating an analytics error events for it (code: 503) (https://github.com/Adyen/adyen-web/pull/4339)

- Improved: Null-safety in Drop-in and hide the deducted balance of a partial payment when its amount is missing. (https://github.com/Adyen/adyen-web/pull/4318)

- Improved: UIElement.onComplete is renamed to UIElement.onActionComplete (https://github.com/Adyen/adyen-web/pull/4289)

## Bug fixes

- Fixed: Google Pay now handles a missing wallet SDK safely and reports missing required configuration as an `IMPLEMENTATION_ERROR`. (https://github.com/Adyen/adyen-web/pull/4310)

- Fixed: Calling `actions.reject()` in `beforeSubmit` no longer triggers `onPaymentFailed` for Apple Pay, Google Pay, Amazon Pay and ANCV. (thanks to @24tiy) (https://github.com/Adyen/adyen-web/pull/4331)

- Fixed: Missing keyboard focus indicator on the amount radio buttons of the Donation component. (https://github.com/Adyen/adyen-web/pull/4350)

- Fixed: Types were made more strict within the Apple Pay component. (https://github.com/Adyen/adyen-web/pull/4314)

- Fixed: ANCV no longer makes the payments call when the order could not be created, and its pay button is re-enabled so the shopper can try again. (thanks to @24tiy) (https://github.com/Adyen/adyen-web/pull/4331)

- Fixed: Calling `checkout.update({ secondaryAmount }, { shouldReinitializeCheckout: false })` without an `amount` now falls back to the current amount instead of cancelling the update with an "Invalid amount object" warning. (https://github.com/Adyen/adyen-web/pull/4306)

- Fixed: Keyboard users can now navigate back to a single stored card (or single regular payment method) in Drop-in after selecting another payment method (https://github.com/Adyen/adyen-web/pull/4343)

- Fixed: copying to the clipboard no longer raises an unhandled error when the fallback copy input cannot be created (https://github.com/Adyen/adyen-web/pull/4319)

- Fixed: Null-safety in the SDK core, analytics and payment-methods processing, and `onAdditionalDetails` now types `component` as possibly `undefined` since it is not passed when called via `checkout.submitDetails()`. (https://github.com/Adyen/adyen-web/pull/4306)

- Fixed: Strict nul checks, and improved unit test coverage in the Securedfields dir (https://github.com/Adyen/adyen-web/pull/4307)

- Fixed: iOS keypadFix no longer steals focus from unrelated elements when no SecuredField has focus (https://github.com/Adyen/adyen-web/pull/4296)

- Fixed: Setting `risk.onComplete`, `risk.onError` or `srConfig.node` to `undefined` no longer throws. (https://github.com/Adyen/adyen-web/pull/4321)


