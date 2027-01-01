<!-- Source URL: https://developer.paypal.com/sdk/android/add-payment-methods/payment-buttons.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Add and customize PayPal, Pay Later, and PayPal Credit buttons
description: Add and customize the PayPal, Pay Later, and PayPal Credit buttons
  in your Android app.
badges:
  - type: neutral
    text: Mobile SDK v3
---

# Add and customize PayPal, Pay Later, and PayPal Credit buttons (/sdk/android/add-payment-methods/payment-buttons)



The SDK ships PayPal-branded buttons you drop into your layout: `PayPalButton`, `PayLaterButton`, and `PayPalCreditButton`, all part of the `payment-buttons` module. Use these because they carry PayPal's wordmark, brand colors, typography through the PayPalOpen font, and accessibility.

> **Info:** Complete [Install and set up](/sdk/android/install-and-setup).

## Add a button [#add-a-button]

Declare the button in your layout. It renders without an order or session:

```xml
<com.paypal.android.paymentbuttons.PayPalButton
    android:id="@+id/payPalButton"
    android:layout_width="match_parent"
    android:layout_height="wrap_content" />
```

Or create it programmatically with `PayPalButton(context)`.

## Customize [#customize]

Set these in code or through the XML attribute. The `PayPalButton` class supports color, label, shape, and size.

| Property (code)      | XML attribute          | Values                                                                      | Default                                    |
| -------------------- | ---------------------- | --------------------------------------------------------------------------- | ------------------------------------------ |
| `color`              | `paypal_color`         | `PayPalButtonColor`: `GOLD`, `BLUE`, `WHITE`, `BLACK`, `SILVER`             | `GOLD`                                     |
| `label`              | `paypal_label`         | `PayPalButtonLabel`: `PAYPAL` (wordmark only), `CHECKOUT`, `BUY_NOW`, `PAY` | `PAYPAL`                                   |
| `shape`              | `payment_button_shape` | `PaymentButtonShape`: `ROUNDED`, `PILL`, `RECTANGLE`                        | `ROUNDED` (or your Material theme's shape) |
| `size`               | `payment_button_size`  | `PaymentButtonSize` (defaults to `MEDIUM`)                                  | `MEDIUM`                                   |
| `customCornerRadius` | none                   | `Float` (dp), an alternative to `shape` that you cannot combine with it     | none                                       |

```kotlin
payPalButton.color = PayPalButtonColor.GOLD
payPalButton.label = PayPalButtonLabel.CHECKOUT
payPalButton.shape = PaymentButtonShape.PILL
```

Notes:

* The `GOLD` color is the recommended default. PayPal's research shows it converts best. The `BLUE` color is the preferred alternative. The `WHITE`, `BLACK`, and `SILVER` colors are secondary.
* The `WHITE` color renders with an outline for contrast.
* Use these built-in options to stay brand-compliant.
* For Pay Later or PayPal Credit, use `PayLaterButton` or `PayPalCreditButton`. The `PayLaterButton` class shares the color enum (`PayPalButtonColor`) with `PayPalButton` and also exposes a `paylater_color` XML attribute. The `PayPalCreditButton` class has its own distinct enum, `PayPalCreditButtonColor` (`DARK_BLUE`, `BLACK`, `GOLD`, `WHITE`).

## Handle taps [#handle-taps]

Attach a click listener and start checkout from it:

```kotlin
payPalButton.setOnClickListener { beginCheckout() }
```

The `beginCheckout()` method prepares the session, creates the order, and calls `start()`.

## Accessibility and localization [#accessibility-and-localization]

The `PayPalButton` and `PayPalCreditButton` classes set their own content description so screen readers announce them correctly. The `PayLaterButton` class does not set one, so add your own through `android:contentDescription` if you use it. The module ships English strings only today. Make sure your layout gives the button an adequate touch target and sufficient contrast against its background.

## See also [#see-also]

* [PayPal Checkout](/sdk/android/add-payment-methods/paypal-checkout): the checkout flow the button triggers, including order creation and result handling.
* [Troubleshooting](/sdk/android/troubleshooting): diagnose common build and integration failures by symptom.
