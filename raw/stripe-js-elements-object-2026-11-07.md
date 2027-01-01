<!-- Source URL: https://docs.stripe.com/js/elements_object -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## The Elements object

[Stripe Elements](https://docs.stripe.com/payments/elements.md) are customizable UI components used to collect sensitive information in your payment forms.

Use an `Elements` instance to create and manage a group of individual [Element](https://docs.stripe.com/js/element.md) instances.

## Create an Elements instance

`stripe.elements(options?: object)`

This method creates an `Elements` instance, which manages a group of elements.

For the [Payment Element created without an Intent](https://docs.stripe.com/payments/accept-a-payment-deferred.md) and the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md), see the [Elements object without an Intent](https://docs.stripe.com/js/elements_object/create_without_intent.md) reference instead.

- `options`
  A set of options to create this `Elements` instance with.
    - `fonts`
      An array of custom fonts, which elements created from the `Elements` object can use. Fonts can be specified as [CssFontSource](#css_font_source_object) or [CustomFontSource](#custom_font_source_object) objects.
    - `locale`
      The [locale](#supported_locales) used to localize all text that Elements displays, including labels, placeholders, buttons, and error messages.
Default is `auto` (Stripe detects the locale of the browser).

This option doesn't affect content that Stripe doesn't render, such as browser and wallet payment sheets (for example, Apple Pay and Google Pay), which use the customer's browser or device language. It also doesn't translate text you provide, such as custom payment method names.

Setting the locale does not affect the behavior of postal code validation—a valid postal code for the billing country of the card is still required.

To indicate the direction of text for *right to left* languages such as Arabic and Hebrew, mount Elements underneath an HTML element that includes the `dir="rtl"` attribute.
    - `clientSecret`
      Required to use with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and the [Contact Details Element](https://docs.stripe.com/payments/link.md).

The [client secret](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-client_secret) for a PaymentIntent or SetupIntent.
    - `appearance`
      Supported for the [Payment Element](https://docs.stripe.com/payments/payment-element.md), the [Contact Details Element](https://docs.stripe.com/payments/link.md), and the [Address Element](https://docs.stripe.com/elements/address-element/.md).

Match the design of your site with the [appearance option](https://docs.stripe.com/elements/appearance-api.md).
The layout of each Element stays consistent, but you can modify colors, fonts, borders, padding, and more.
    - `loader`
      Supported for the [Payment Element](https://docs.stripe.com/payments/payment-element.md), the [Contact Details Element](https://docs.stripe.com/payments/link.md), and the [Address Element](https://docs.stripe.com/elements/address-element/.md).

Display skeleton loader UI while waiting for Elements to be fully loaded, after they are mounted.
Default is `'auto'` (Stripe determines if a loader UI should be shown).
    - `currency`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md).

Influences available payment methods when creating SetupIntents with [automatic_payment_methods](https://docs.stripe.com/api/setup_intents/create.md#create_setup_intent-automatic_payment_methods).
Payment Element renders the payment methods enabled in the [Stripe Dashboard](https://dashboard.stripe.com/settings/payment_methods) that support the provided currency.

Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md).
    - `customerSessionClientSecret`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Address Element](https://docs.stripe.com/elements/address-element.md).

The client_secret returned from create a [CustomerSession](https://docs.stripe.com/api/customer_sessions.md) associated with the [Customer ID](https://docs.stripe.com/api/customers/object.md#customer_object-id) for that session.
    - `syncAddressCheckbox`
      Used with the [Address Element](https://docs.stripe.com/elements/address-element.md).

The `syncAddressCheckbox` parameter configures which Address Element to show the checkbox above.

The checkbox allows the customer the option to sync billing and shipping addresses when multiple Address Elements are used, one of each mode, in a single Elements instance.

Default is `'billing'`. `'none'` opts out of showing the checkbox in either Address Element.
    - `paymentMethodCreation`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Allows PaymentMethods to be created from the Elements instance using [stripe.createPaymentMethod](https://docs.stripe.com/js/payment_methods/create_payment_method_elements.md).

**NOTE:** The Express Checkout Element doesn't support [stripe.createPaymentMethod](https://docs.stripe.com/js/payment_methods/create_payment_method_elements.md) with [Amazon Pay](https://docs.stripe.com/payments/amazon-pay.md) or [Klarna](https://docs.stripe.com/payments/klarna.md). Use [stripe.createConfirmationToken](https://docs.stripe.com/js/confirmation_tokens/create_confirmation_token.md) instead. Card installments are also unsupported and either blocks showing the plan selection UI, or raises an error for manual enablement using `paymentMethodOptions`.
    - `customPaymentMethods`
      Supported for the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

An array of [custom payment methods](https://docs.stripe.com/payments/payment-element/custom-payment-methods.md) to display in the [Payment Element](https://docs.stripe.com/payments/payment-element.md) or [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).
The custom payment methods must be registered in the [Stripe Dashboard](https://dashboard.stripe.com/settings/custom_payment_methods).
      - `id`
        The ID of the [custom payment method type](https://dashboard.stripe.com/settings/custom_payment_methods), prefixed with `cpmt_`.
      - `options`
        A set of options that configure the custom payment method. `options` and `payment` are mutually exclusive.
        - `type`
          The form type of the custom payment method.
        - `subtitle`
          A subtitle contains additional information about the custom payment method.
      - `payment`
        A set of options that configure the custom payment method in the [Payment Element](https://docs.stripe.com/payments/payment-element.md). This is an alias of `options`. `payment` and `options` are mutually exclusive.
        - `type`
          The form type of the custom payment method.
        - `subtitle`
          A subtitle contains additional information about the custom payment method.
    - `externalPaymentMethodTypes (deprecated)`
      _This param has been deprecated in favor of [custom payment methods](https://docs.stripe.com/js/elements_object/create.md#stripe_elements-options-customPaymentMethods), which offers more flexibility._

The [external payment methods](https://docs.stripe.com/payments/external-payment-methods.md) to be displayed in the [Payment Element](https://docs.stripe.com/payments/payment-element.md) that you are already integrated with.
Must be an [available external payment methods](https://docs.stripe.com/payments/external-payment-methods.md#available-external-payment-methods).
    - `disallowedCardBrands`
      Supported for the [Payment Element](https://docs.stripe.com/payments/payment-element.md).

By default, the Payment Element supports [multiple card brands](https://docs.stripe.com/payments/cards/supported-card-brands.md) in the card input field, Apple Pay, and Google Pay.

Provide a list of card brands to disallow. Valid values are `visa`, `mastercard`, `american_express`, and `discover_global_network`. The `discover_global_network` value includes Discover, Diners, JCB, UnionPay, and Elo.

You can't disallow every supported card brand.

The Payment Element applies this option as client-side validation. It isn't server-side enforcement of your payment policy. See [Enforce card restrictions](https://docs.stripe.com/payments/customize-payment-methods.md#enforce-card-restrictions) for server-side enforcement options.
    - `disallowedCardFundingTypes`
      Supported for the [Payment Element](https://docs.stripe.com/payments/payment-element.md).

Provide a list of card funding types to disallow in the Payment Element. Valid values are `credit`, `debit`, and `prepaid`.

You can't disallow every supported card funding type.

The Payment Element applies this option as client-side validation. It isn't server-side enforcement of your payment policy. See [Enforce card restrictions](https://docs.stripe.com/payments/customize-payment-methods.md#enforce-card-restrictions) for server-side enforcement options.

### Example

```title
Create an Elements instance
```

## Create an Elements instance without an intent

`stripe.elements(options?: object)`

This method creates an `Elements` instance, which manages a group of elements.

This reference applies to the [Payment Element created without an Intent](https://docs.stripe.com/payments/accept-a-payment-deferred.md), [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md), and [Card Elements](https://docs.stripe.com/payments/card-element.md). For other elements, see the [Elements object](https://docs.stripe.com/js/elements_object/create.md) reference instead.

- `options`
  A set of options to create this `Elements` instance with.
    - `fonts`
      An array of custom fonts, which elements created from the `Elements` object can use. Fonts can be specified as [CssFontSource](#css_font_source_object) or [CustomFontSource](#custom_font_source_object) objects.
    - `locale`
      The [locale](#supported_locales) used to localize all text that Elements displays, including labels, placeholders, buttons, and error messages.
Default is `auto` (Stripe detects the locale of the browser).

This option doesn't affect content that Stripe doesn't render, such as browser and wallet payment sheets (for example, Apple Pay and Google Pay), which use the customer's browser or device language. It also doesn't translate text you provide, such as custom payment method names.

Setting the locale does not affect the behavior of postal code validation—a valid postal code for the billing country of the card is still required.

To indicate the direction of text for *right to left* languages such as Arabic and Hebrew, mount Elements underneath an HTML element that includes the `dir="rtl"` attribute.
    - `mode`
      Required to use with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Filters out payment methods based on intended use.
    - `currency`
      Required to use with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md).
    - `amount`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md). Required when `mode` is `payment` or `subscription`.

Shown in Apple Pay, Google Pay, or Buy now, pay later UIs. The amount intended to be collected from the customer right now. A positive integer representing how much to charge in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge 1.00 USD or 100 to charge 100 JPY, a zero-decimal currency).

The minimum amount is 0.50 USD or [equivalent in charge currency](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts). If `mode` is `subscription`, the value supports 0 to account for coupons and free trials, but any amount above 0 is subject to the minimum.

The amount value supports up to eight digits (e.g., a value of 99999999 for a 999,999.99 USD charge).
    - `setupFutureUsage`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Indicates that you intend to make future payments with the payment details collected by the Payment Element.

This should match the [setup_future_usage](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-setup_future_usage) provided on the Intent used when confirming payment.
    - `captureMethod`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Influences available payment methods. This should match the [capture_method](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-capture_method) provided on the Intent used when confirming payment.
    - `onBehalfOf`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md), [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md), and [Card Elements](https://docs.stripe.com/payments/card-element.md).

The Stripe account ID which is the business of record. See [use cases](https://docs.stripe.com/connect/charges.md) to determine if this option is relevant for your integration. This should match the [on_behalf_of](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-on_behalf_of) provided on the Intent used when confirming payment.
    - `paymentMethodConfiguration`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

The [payment method configuration](https://docs.stripe.com/api/payment_method_configurations.md) to use when managing your payment methods from the [Stripe Dashboard](https://dashboard.stripe.com/settings/payment_methods). If none is specified, your default configuration is used.
    - `paymentMethodOptions`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Additional payment-method-specific options for configuring behavior when initialized without an intent.
      - `acss_debit`
        If this is an `acss_debit` PaymentMethod, this sub-hash contains details about the ACSS Debit payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `affirm`
        If this is an `affirm` PaymentMethod, this sub-hash contains details about the Affirm payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `afterpay_clearpay`
        If this is an `afterpay_clearpay` PaymentMethod, this sub-hash contains details about the Afterpay / Clearpay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `alipay`
        If this is an `alipay` PaymentMethod, this sub-hash contains details about the Alipay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `amazon_pay`
        If this is an `amazon_pay` PaymentMethod, this sub-hash contains details about the Amazon Pay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `au_becs_debit`
        If this is an `au_becs_debit` PaymentMethod, this sub-hash contains details about the BECS Debit payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `bacs_debit`
        If this is a `bacs_debit` PaymentMethod, this sub-hash contains details about the Bacs Debit payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `bancontact`
        If this is a `bancontact` PaymentMethod, this sub-hash contains details about the Bancontact payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `blik`
        If this is a `blik` PaymentMethod, this sub-hash contains details about the BLIK payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `boleto`
        If this is a `boleto` PaymentMethod, this sub-hash contains details about the Boleto payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `card`
        If this is a `card` PaymentMethod, this sub-hash contains details about the card payment method options.
        - `require_cvc_recollection`
          When enabled, using a card that is attached to a customer will require the CVC to be provided again.
When providing a `customerSessionClientSecret` and using the Payment Element, the Payment Element will prompt for CVC recollection.
        - `installments`
          Installment configuration.
          - `enabled`
            When `true`, shows the card installment plan selection UI (depending on issuer and country support) if you don't manage your payment methods in the [Stripe Dashboard](https://dashboard.stripe.com/settings/payment_methods).
 You must set `mode='payment'` _and_ explicitly specify `allowedPaymentMethodTypes` in the Elements `options`. Setting installments to `true` without these settings returns an error.
 Incompatible with `paymentMethodCreation='manual'`.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `cashapp`
        If this is a `cashapp` PaymentMethod, this sub-hash contains details about the Cash App Pay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `crypto`
        If this is a `crypto` PaymentMethod, this sub-hash contains details about the Crypto payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `customer_balance`
        If this is a `customer_balance` PaymentMethod, this sub-hash contains details about the Customer Balance payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `eps`
        If this is an `eps` PaymentMethod, this sub-hash contains details about the EPS payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `fpx`
        If this is an `fpx` PaymentMethod, this sub-hash contains details about the FPX payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `giropay`
        If this is a `giropay` PaymentMethod, this sub-hash contains details about the giropay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `grabpay`
        If this is a `grabpay` PaymentMethod, this sub-hash contains details about the GrabPay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `ideal`
        If this is an `ideal` PaymentMethod, this sub-hash contains details about the iDEAL payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `kakao_pay`
        If this is a `kakao_pay` PaymentMethod, this sub-hash contains details about the Kakao Pay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `klarna`
        If this is a `klarna` PaymentMethod, this sub-hash contains details about the Klarna payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `konbini`
        If this is a `konbini` PaymentMethod, this sub-hash contains details about the Konbini payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `kr_card`
        If this is a `kr_card` PaymentMethod, this sub-hash contains details about the Korean card payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `link`
        If this is a `link` PaymentMethod, this sub-hash contains details about the Link payment method options (Link is also known as Onelink in the UK).
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `mb_way`
        If this is a `mb_way` PaymentMethod, this sub-hash contains details about the MB WAY payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `mobilepay`
        If this is a `mobilepay` PaymentMethod, this sub-hash contains details about the MobilePay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `multibanco`
        If this is a `multibanco` PaymentMethod, this sub-hash contains details about the Multibanco payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `naver_pay`
        If this is a `naver_pay` PaymentMethod, this sub-hash contains details about the Naver Pay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `nz_bank_account`
        If this is a `nz_bank_account` PaymentMethod, this sub-hash contains details about the New Zealand bank account payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `oxxo`
        If this is an `oxxo` PaymentMethod, this sub-hash contains details about the OXXO payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `p24`
        If this is a `p24` PaymentMethod, this sub-hash contains details about the Przelewy24 payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `paynow`
        If this is a `paynow` PaymentMethod, this sub-hash contains details about the PayNow payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `pix`
        If this is a `pix` PaymentMethod, this sub-hash contains details about the Pix payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `paypal`
        If this is a `paypal` PaymentMethod, this sub-hash contains details about the PayPal payment method options.
        - `capture_method`
          Controls when the funds will be captured.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `promptpay`
        If this is a `promptpay` PaymentMethod, this sub-hash contains details about the PromptPay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `revolut_pay`
        If this is a `revolut_pay` PaymentMethod, this sub-hash contains details about the Revolut Pay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `satispay`
        If this is a `satispay` PaymentMethod, this sub-hash contains details about the Satispay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `sepa_debit`
        If this is a `sepa_debit` PaymentMethod, this sub-hash contains details about the SEPA Debit payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `sequra`
        If this is a `sequra` PaymentMethod, this sub-hash contains details about the SeQura payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `sofort`
        If this is a `sofort` PaymentMethod, this sub-hash contains details about the Sofort payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `sunbit`
        If this is a `sunbit` PaymentMethod, this sub-hash contains details about the Sunbit payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `swish`
        If this is a `swish` PaymentMethod, this sub-hash contains details about the Swish payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `twint`
        If this is a `twint` PaymentMethod, this sub-hash contains details about the TWINT payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `upi`
        If this is a `upi` PaymentMethod, this sub-hash contains details about the UPI payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `us_bank_account`
        If this is a `us_bank_account` PaymentMethod, this sub-hash contains details about the US bank account payment method options.
        - `verification_method`
          Verification method for the US bank account collection flow
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
        - `financial_connections`
          Additional fields for Financial Connections session creation
          - `permissions`
            The list of permissions to request. If this parameter is passed, the `payment_method` permission must be included. Valid permissions include: `balances`, `ownership`, `payment_method`, and `transactions`.
          - `prefetch`
            The list of permissions that you would like to retrieve upon creation. Valid permissions include: `balances`, `ownership`, and `transactions`.
      - `wechat_pay`
        If this is a `wechat_pay` PaymentMethod, this sub-hash contains details about the WeChat Pay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `zip`
        If this is a `zip` PaymentMethod, this sub-hash contains details about the Zip payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
    - `appearance`
      Supported for the [Payment Element](https://docs.stripe.com/payments/payment-element.md), the [Contact Details Element](https://docs.stripe.com/payments/link.md), the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md), and the [Address Element](https://docs.stripe.com/elements/address-element/.md).

Match the design of your site with the [appearance option](https://docs.stripe.com/elements/appearance-api.md).
The layout of each Element stays consistent, but you can modify colors, fonts, borders, padding, and more.
    - `loader`
      Supported for the [Payment Element](https://docs.stripe.com/payments/payment-element.md), the [Contact Details Element](https://docs.stripe.com/payments/link.md), and the [Address Element](https://docs.stripe.com/elements/address-element/.md).

Display skeleton loader UI while waiting for Elements to be fully loaded, after they are mounted.
Default is `'auto'` (Stripe determines if a loader UI should be shown).
    - `customerSessionClientSecret`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Address Element](https://docs.stripe.com/elements/address-element.md).

The client_secret returned from create a [CustomerSession](https://docs.stripe.com/api/customer_sessions.md) associated with the [Customer ID](https://docs.stripe.com/api/customers/object.md#customer_object-id) for that session.
    - `syncAddressCheckbox`
      Used with the [Address Element](https://docs.stripe.com/elements/address-element.md).

The `syncAddressCheckbox` parameter configures which Address Element to show the checkbox above.

The checkbox allows the customer the option to sync billing and shipping addresses when multiple Address Elements are used, one of each mode, in a single Elements instance.

Default is `'billing'`. `'none'` opts out of showing the checkbox in either Address Element.
    - `paymentMethodCreation`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Allows PaymentMethods to be created from the Elements instance using [stripe.createPaymentMethod](https://docs.stripe.com/js/payment_methods/create_payment_method_elements.md).

**NOTE:** The Express Checkout Element doesn't support [stripe.createPaymentMethod](https://docs.stripe.com/js/payment_methods/create_payment_method_elements.md) with [Amazon Pay](https://docs.stripe.com/payments/amazon-pay.md) or [Klarna](https://docs.stripe.com/payments/klarna.md). Use [stripe.createConfirmationToken](https://docs.stripe.com/js/confirmation_tokens/create_confirmation_token.md) instead. Card installments are also unsupported and either blocks showing the plan selection UI, or raises an error for manual enablement using `paymentMethodOptions`.
    - `allowedPaymentMethodTypes`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

The list of payment method types to allow for this payment. From this list, Stripe automatically renders the relevant payment methods. You can omit this attribute to manage your payment methods from the [Stripe Dashboard](https://dashboard.stripe.com/settings/payment_methods).
    - `excludedPaymentMethodTypes`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

The list of payment method types to exclude from use with this payment.
    - `customPaymentMethods`
      Supported for the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

An array of [custom payment methods](https://docs.stripe.com/payments/payment-element/custom-payment-methods.md) to display in the [Payment Element](https://docs.stripe.com/payments/payment-element.md) or [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).
The custom payment methods must be registered in the [Stripe Dashboard](https://dashboard.stripe.com/settings/custom_payment_methods).
      - `id`
        The ID of the [custom payment method type](https://dashboard.stripe.com/settings/custom_payment_methods), prefixed with `cpmt_`.
      - `options`
        A set of options that configure the custom payment method. `options` and `payment` are mutually exclusive.
        - `type`
          The form type of the custom payment method.
        - `subtitle`
          A subtitle contains additional information about the custom payment method.
      - `payment`
        A set of options that configure the custom payment method in the [Payment Element](https://docs.stripe.com/payments/payment-element.md). This is an alias of `options`. `payment` and `options` are mutually exclusive.
        - `type`
          The form type of the custom payment method.
        - `subtitle`
          A subtitle contains additional information about the custom payment method.
    - `disallowedCardBrands`
      Supported for the [Payment Element](https://docs.stripe.com/payments/payment-element.md).

By default, the Payment Element supports [multiple card brands](https://docs.stripe.com/payments/cards/supported-card-brands.md) in the card input field, Apple Pay, and Google Pay.

Provide a list of card brands to disallow. Valid values are `visa`, `mastercard`, `american_express`, and `discover_global_network`. The `discover_global_network` value includes Discover, Diners, JCB, UnionPay, and Elo.

You can't disallow every supported card brand.

The Payment Element applies this option as client-side validation. It isn't server-side enforcement of your payment policy. See [Enforce card restrictions](https://docs.stripe.com/payments/customize-payment-methods.md#enforce-card-restrictions) for server-side enforcement options.
    - `disallowedCardFundingTypes`
      Supported for the [Payment Element](https://docs.stripe.com/payments/payment-element.md).

Provide a list of card funding types to disallow in the Payment Element. Valid values are `credit`, `debit`, and `prepaid`.

You can't disallow every supported card funding type.

The Payment Element applies this option as client-side validation. It isn't server-side enforcement of your payment policy. See [Enforce card restrictions](https://docs.stripe.com/payments/customize-payment-methods.md#enforce-card-restrictions) for server-side enforcement options.

### Example

```title
Create an Elements instance without an intent
```

## Update Elements Options

`elements.update(options: object)`

This method updates options on an existing instance of `Elements`. Note that not all options are updatable.

**Starting in Stripe.js `dahlia`**, this method returns a `Promise` that resolves when the update has been applied to all rendered Elements.
You can also listen for the `update-end` event as an alternative to awaiting the `Promise`.

- `options`
  A set of options to update this `Elements` instance with.
    - `locale`
      The [locale](#supported_locales) used to localize all text that Elements displays, including labels, placeholders, buttons, and error messages.
Default is `auto` (Stripe detects the locale of the browser).

This option doesn't affect content that Stripe doesn't render, such as browser and wallet payment sheets (for example, Apple Pay and Google Pay), which use the customer's browser or device language. It also doesn't translate text you provide, such as custom payment method names.

Setting the locale does not affect the behavior of postal code validation—a valid postal code for the billing country of the card is still required.

To indicate the direction of text for *right to left* languages such as Arabic and Hebrew, mount Elements underneath an HTML element that includes the `dir="rtl"` attribute.
    - `mode`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md).

Filters out payment methods based on intended use.
    - `currency`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md).
    - `amount`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Shown in Apple Pay, Google Pay, or Buy now pay later UIs. The amount intended to be collected from the customer right now.
A positive integer representing how much to charge in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100
to charge ¥100, a zero-decimal currency). The minimum amount is $0.50 US or [equivalent in charge currency](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts).
The amount value supports up to eight digits (e.g., a value of 99999999 for a USD charge of $999,999.99).
    - `setupFutureUsage`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Influences available payment methods and the [terms](https://docs.stripe.com/js/elements_object/create_payment_element.md#payment_element_create-options-terms) shown by the Payment Element.

This should match the [setup_future_usage](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-setup_future_usage) provided on the Intent used when confirming payment.
    - `captureMethod`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Influences available payment methods. This should match the [capture method](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-capture_method) provided on the PaymentIntent or SetupIntent used when confirming payment.
    - `onBehalfOf`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md). This property can't be updated when used with the [Card Element](https://docs.stripe.com/payments/card-element.md).

The Stripe account ID, which is the business of record. Review the [use cases](https://docs.stripe.com/connect/charges.md) to determine if this option is relevant for your integration. Make sure this matches the [on_behalf_of](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-on_behalf_of) provided on the Intent used when confirming payment.
    - `paymentMethodConfiguration`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

The [payment method configuration](https://docs.stripe.com/api/payment_method_configurations.md) to use when managing your payment methods from the [Stripe Dashboard](https://dashboard.stripe.com/settings/payment_methods). If none is specified, your default configuration is used.
    - `paymentMethodOptions`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Additional payment-method-specific options for configuring behavior when initialized without an intent.
      - `acss_debit`
        If this is an `acss_debit` PaymentMethod, this sub-hash contains details about the ACSS Debit payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `affirm`
        If this is an `affirm` PaymentMethod, this sub-hash contains details about the Affirm payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `afterpay_clearpay`
        If this is an `afterpay_clearpay` PaymentMethod, this sub-hash contains details about the Afterpay / Clearpay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `alipay`
        If this is an `alipay` PaymentMethod, this sub-hash contains details about the Alipay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `alma`
        If this is an `alma` PaymentMethod, this sub-hash contains details about the Alma payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `amazon_pay`
        If this is an `amazon_pay` PaymentMethod, this sub-hash contains details about the Amazon Pay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `au_becs_debit`
        If this is an `au_becs_debit` PaymentMethod, this sub-hash contains details about the BECS Debit payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `bacs_debit`
        If this is a `bacs_debit` PaymentMethod, this sub-hash contains details about the Bacs Debit payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `bancontact`
        If this is a `bancontact` PaymentMethod, this sub-hash contains details about the Bancontact payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `billie`
        If this is a `billie` PaymentMethod, this sub-hash contains details about the Billie payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `blik`
        If this is a `blik` PaymentMethod, this sub-hash contains details about the BLIK payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `boleto`
        If this is a `boleto` PaymentMethod, this sub-hash contains details about the Boleto payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `card`
        If this is a `card` PaymentMethod, this sub-hash contains details about the card payment method options.
        - `require_cvc_recollection`
          When enabled, using a card that is attached to a customer will require the CVC to be provided again.
When providing a `customerSessionClientSecret` and using the Payment Element, the Payment Element will prompt for CVC recollection.
        - `installments`
          Installment configuration.
          - `enabled`
            When `true`, shows the card installment plan selection UI (depending on issuer and country support) if you don't manage your payment methods in the [Stripe Dashboard](https://dashboard.stripe.com/settings/payment_methods).
You must set `mode='payment'` _and_ explicitly specify `allowedPaymentMethodTypes` in the Elements `options`. Setting installments to `true` without these settings returns an error.
Incompatible with `paymentMethodCreation='manual'`.
      - `cashapp`
        If this is a `cashapp` PaymentMethod, this sub-hash contains details about the Cash App Pay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `crypto`
        If this is a `crypto` PaymentMethod, this sub-hash contains details about the Crypto payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `eps`
        If this is an `eps` PaymentMethod, this sub-hash contains details about the EPS payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `fpx`
        If this is an `fpx` PaymentMethod, this sub-hash contains details about the FPX payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `giropay`
        If this is a `giropay` PaymentMethod, this sub-hash contains details about the giropay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `grabpay`
        If this is a `grabpay` PaymentMethod, this sub-hash contains details about the GrabPay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `ideal`
        If this is an `ideal` PaymentMethod, this sub-hash contains details about the iDEAL payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `klarna`
        If this is a `klarna` PaymentMethod, this sub-hash contains details about the Klarna payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `konbini`
        If this is a `konbini` PaymentMethod, this sub-hash contains details about the Konbini payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `link`
        If this is a `link` PaymentMethod, this sub-hash contains details about the Link payment method options (Link is also known as Onelink in the UK).
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `mobilepay`
        If this is a `mobilepay` PaymentMethod, this sub-hash contains details about the MobilePay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `multibanco`
        If this is a `multibanco` PaymentMethod, this sub-hash contains details about the Multibanco payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `netbanking`
        If this is a `netbanking` PaymentMethod, this sub-hash contains details about the NetBanking payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `oxxo`
        If this is an `oxxo` PaymentMethod, this sub-hash contains details about the OXXO payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `p24`
        If this is a `p24` PaymentMethod, this sub-hash contains details about the Przelewy24 payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `paynow`
        If this is a `paynow` PaymentMethod, this sub-hash contains details about the PayNow payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `paypal`
        If this is a `paypal` PaymentMethod, this sub-hash contains details about the PayPal payment method options.
        - `capture_method`
          Controls when the funds will be captured.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `promptpay`
        If this is a `promptpay` PaymentMethod, this sub-hash contains details about the PromptPay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `revolut_pay`
        If this is a `revolut_pay` PaymentMethod, this sub-hash contains details about the Revolut Pay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `satispay`
        If this is a `satispay` PaymentMethod, this sub-hash contains details about the Satispay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `sepa_debit`
        If this is a `sepa_debit` PaymentMethod, this sub-hash contains details about the SEPA Debit payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `sequra`
        If this is a `sequra` PaymentMethod, this sub-hash contains details about the SeQura payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `sofort`
        If this is a `sofort` PaymentMethod, this sub-hash contains details about the Sofort payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `sunbit`
        If this is a `sunbit` PaymentMethod, this sub-hash contains details about the Sunbit payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `swish`
        If this is a `swish` PaymentMethod, this sub-hash contains details about the Swish payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `twint`
        If this is a `twint` PaymentMethod, this sub-hash contains details about the TWINT payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
      - `upi`
        If this is a `upi` PaymentMethod, this sub-hash contains details about the UPI payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
      - `us_bank_account`
        If this is a `us_bank_account` PaymentMethod, this sub-hash contains details about the US bank account payment method options.
        - `verification_method`
          Verification method for the US bank account collection flow
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
          - `off_session`
            Use `off_session` if your customer may or may not be present in your checkout flow.
          - `on_session`
            Use `on_session` if you intend to only reuse the payment method when your customer is present in your checkout flow.
        - `financial_connections`
          Additional fields for Financial Connections session creation
          - `permissions`
            The list of permissions to request. If this parameter is passed, the `payment_method` permission must be included. Valid permissions include: `balances`, `ownership`, `payment_method`, and `transactions`.
          - `prefetch`
            The list of permissions that you would like to retrieve upon creation. Valid permissions include: `balances`, `ownership`, and `transactions`.
      - `wechat_pay`
        If this is a `wechat_pay` PaymentMethod, this sub-hash contains details about the WeChat Pay payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
      - `zip`
        If this is a `zip` PaymentMethod, this sub-hash contains details about the Zip payment method options.
        - `setup_future_usage`
          Indicates that you intend to make future payments with the payment details collected by the Payment Element.
          - `none`
            Use `none` if you do not intend to reuse this payment method and want to override the top-level setup_future_usage value for this payment method.
    - `appearance`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

Match the design of your site with the [appearance option](https://docs.stripe.com/elements/appearance-api.md).
The layout of each Element stays consistent, but you can modify colors, fonts, borders, padding, and more.
    - `fonts`
      An array of custom fonts, which elements created from the `Elements` object can use. Fonts can be specified as [CssFontSource](#css_font_source_object) or [CustomFontSource](#custom_font_source_object) objects.

Any fonts that have already been loaded during creation or previous updates will be ignored.
    - `customerSessionClientSecret`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Address Element](https://docs.stripe.com/elements/address-element.md).

The client_secret returned from create a [CustomerSession](https://docs.stripe.com/api/customer_sessions.md) associated with the [Customer ID](https://docs.stripe.com/api/customers/object.md#customer_object-id). When the `customerSessionClientSecret` is used with `element.update()`, saved payment methods associated with the previous session are cleared, and the payment element is re-rendered with any saved payment methods associated with the updated secret.
    - `allowedPaymentMethodTypes`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

The list of payment method types to allow for this payment. From this list, Stripe automatically renders the relevant payment methods. You can omit this attribute to manage your payment methods from the [Stripe Dashboard](https://dashboard.stripe.com/settings/payment_methods).
    - `excludedPaymentMethodTypes`
      Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and the [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

The list of payment method types to exclude from use with this payment.
    - `customPaymentMethods`
      Supported for the [Payment Element](https://docs.stripe.com/payments/payment-element.md) and [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).

An array of [custom payment methods](https://docs.stripe.com/payments/payment-element/custom-payment-methods.md) to display in the [Payment Element](https://docs.stripe.com/payments/payment-element.md) or [Express Checkout Element](https://docs.stripe.com/elements/express-checkout-element.md).
The custom payment methods must be registered in the [Stripe Dashboard](https://dashboard.stripe.com/settings/custom_payment_methods).
      - `id`
        The ID of the [custom payment method type](https://dashboard.stripe.com/settings/custom_payment_methods), prefixed with `cpmt_`.
      - `options`
        A set of options that configure the custom payment method. `options` and `payment` are mutually exclusive.
        - `type`
          The form type of the custom payment method.
        - `subtitle`
          A subtitle contains additional information about the custom payment method.
      - `payment`
        A set of options that configure the custom payment method in the [Payment Element](https://docs.stripe.com/payments/payment-element.md). This is an alias of `options`. `payment` and `options` are mutually exclusive.
        - `type`
          The form type of the custom payment method.
        - `subtitle`
          A subtitle contains additional information about the custom payment method.

### Example

```title
Update Elements
```

## Update-end event

`elements.on(event: 'update-end', handler: function)`

Triggered when the call to `elements.update()` is complete.

- `event`
  The name of the event.
In this case, `update-end`.

- `handler`
  `handler() => void` is a **callback function** that you provide that will be called when the event is fired.

### Example

```title
Handle an Elements update-end event
```

## Fetch Server Updates

`elements.fetchUpdates()`

Used with the [Payment Element](https://docs.stripe.com/payments/payment-element.md).

This method fetches updates from the associated [PaymentIntent](https://docs.stripe.com/api/payment_intents.md) or [SetupIntent](https://docs.stripe.com/api/setup_intents.md) on an existing instance of `Elements`, and reflects these updates in the Payment Element.

### Example

```title
Fetch Server Updates
```

## Submit 

`elements.submit()`

Use `elements.submit()` when creating the [Elements object without an Intent](#stripe_elements_no_intent).

Before confirming a payment, call `elements.submit()` to validate the form fields and collect any data required for [wallets](#payment_element_create-options-wallets). You must wait for this function's promise to resolve (using `async` or `.then`) before performing any other operations.

### Example

```title
Submit Elements
```
