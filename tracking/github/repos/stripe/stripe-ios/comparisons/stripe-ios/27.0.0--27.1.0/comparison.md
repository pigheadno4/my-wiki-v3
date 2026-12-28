# GitHub package comparison

- Repository: `stripe/stripe-ios`
- Package: `stripe-ios`
- From: `27.0.0` (`e1508a3a028e3c7e1eb30e21f911355b128a34a8`)
- To: `27.1.0` (`90e5ebedfd352b80d65a106b7b3309cf97ac659c`)
- Patch: [diff.patch](diff.patch)

## Changed paths

- `CHANGELOG.md`
- `Example/PaymentSheet Example/PaymentSheet Example/ExampleCheckoutViewController.swift`
- `Example/PaymentSheet Example/PaymentSheet Example/ExampleEmbeddedElementCheckoutViewController.swift`
- `Example/PaymentSheet Example/PaymentSheet Example/ExampleSwiftUIPaymentSheet.swift`
- `StripeConnect/StripeConnect/Source/EmbeddedComponentManager.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Checkout/CheckoutElementsController+Confirm+Link.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Checkout/CheckoutElementsController+Confirm.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Checkout/CheckoutElementsController.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedFormViewController.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedPaymentElement+Internal.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedPaymentElement+LinkInlineAuth.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedPaymentElement+SwiftUI.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedPaymentElement.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedPaymentElementContainerView.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedPaymentMethodsView.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedViewRepresentable.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/LinkInline/EmbeddedKeyboardAvoider.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/LinkInline/EmbeddedLinkInlineAuthController.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/LinkInline/EmbeddedLinkInlineAuthRegistry.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/LinkInline/EmbeddedLinkInlineVerificationEligibility.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/LinkInline/EmbeddedLinkInlineVerificationView.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/LinkInline/EmbeddedVisibilityMonitor.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Link/PayWithNativeLinkController.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Link/PaymentSheet-LinkConfirmOption.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/PaymentSheet+API.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/PaymentSheetError.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/PaymentSheetFlowController.swift`
- `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/PaymentSheetLoader.swift`
- `StripePayments/StripePayments/Source/API Bindings/Models/PaymentMethods/STPPaymentMethodEnums.swift`
- `StripePayments/StripePayments/Source/API Bindings/Models/Shared/LinkSettings.swift`
- `VERSION`

## Upstream changes

- `modified`: `CHANGELOG.md`
- `modified`: `Example/PaymentSheet Example/PaymentSheet Example/ExampleCheckoutViewController.swift`
- `modified`: `Example/PaymentSheet Example/PaymentSheet Example/ExampleEmbeddedElementCheckoutViewController.swift`
- `modified`: `Example/PaymentSheet Example/PaymentSheet Example/ExampleSwiftUIPaymentSheet.swift`
- `modified`: `StripeConnect/StripeConnect/Source/EmbeddedComponentManager.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Checkout/CheckoutElementsController+Confirm+Link.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Checkout/CheckoutElementsController+Confirm.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Checkout/CheckoutElementsController.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedFormViewController.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedPaymentElement+Internal.swift`
- `added`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedPaymentElement+LinkInlineAuth.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedPaymentElement+SwiftUI.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedPaymentElement.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedPaymentElementContainerView.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedPaymentMethodsView.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/EmbeddedViewRepresentable.swift`
- `added`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/LinkInline/EmbeddedKeyboardAvoider.swift`
- `added`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/LinkInline/EmbeddedLinkInlineAuthController.swift`
- `added`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/LinkInline/EmbeddedLinkInlineAuthRegistry.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/LinkInline/EmbeddedLinkInlineVerificationEligibility.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/LinkInline/EmbeddedLinkInlineVerificationView.swift`
- `added`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Embedded/LinkInline/EmbeddedVisibilityMonitor.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Link/PayWithNativeLinkController.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/Link/PaymentSheet-LinkConfirmOption.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/PaymentSheet+API.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/PaymentSheetError.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/PaymentSheetFlowController.swift`
- `modified`: `StripePaymentSheet/StripePaymentSheet/Source/PaymentSheet/PaymentSheetLoader.swift`
- `modified`: `StripePayments/StripePayments/Source/API Bindings/Models/PaymentMethods/STPPaymentMethodEnums.swift`
- `modified`: `StripePayments/StripePayments/Source/API Bindings/Models/Shared/LinkSettings.swift`
- `modified`: `VERSION`
