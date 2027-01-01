<!-- Source URL: https://docs.stripe.com/js/react_stripe_js/elements/elements_provider -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Elements

`Elements` mounts the Stripe Elements context for `@stripe/react-stripe-js`. Wrap the portion
of your React tree that renders individual Element components to make the Stripe object, Elements
instance, and related helpers available via React context.

For the [Payment Element created without an Intent](https://docs.stripe.com/payments/accept-a-payment-deferred.md),
see the [ElementsProvider without an intent](https://docs.stripe.com/js/react_stripe_js/elements/elements_provider_without_intent.md) reference instead.

### Props

- `stripe`
  A [Stripe object](https://docs.stripe.com/js/initializing.md), `null`, or a `Promise` that resolves to a Stripe object or `null`. The value returned from
`loadStripe` is the recommended way to initialize this prop.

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

- `children`
  `Elements` renders its children immediately. Until the Stripe object and Elements instance are ready, `useStripe` and `useElements` return `null` inside them.

### Example

```title
Mount Elements
```
