<!-- Source URL: https://docs.stripe.com/js/react_stripe_js/checkout_form/use_checkout -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## useCheckout

*`useCheckout` is deprecated. Use [useCheckoutElements](https://docs.stripe.com/js/react_stripe_js/checkout/use_checkout_elements.md) inside a [CheckoutElementsProvider](https://docs.stripe.com/js/react_stripe_js/checkout/checkout_provider.md), or [useCheckoutForm](https://docs.stripe.com/js/react_stripe_js/checkout_form/use_checkout_form.md) inside a [CheckoutFormProvider](https://docs.stripe.com/js/react_stripe_js/checkout_form/checkout_form_provider.md). The new hooks provide compile-time type safety for the actions available under each provider.*

The `useCheckout` hook returns a disjoint union describing the loading state:

* `{type: "loading"}`
* `{type: "error", error: { message: string }}`
* `{type: "success", checkout: object }`.

Upon success, it returns a [Session object](https://docs.stripe.com/js/custom_checkout/session_object.md) as well as actions to update the Checkout Session.

### Object properties

- `id`
  The ID of the Checkout Session.

- `billingAddress`
  Billing details of the Customer.
    - `name`
      Full name.
    - `address`
      Address.
      - `country`
        Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
      - `line1`
        Address line 1 (e.g., street, PO Box, or company name).
      - `line2`
        Address line 2 (e.g., apartment, suite, unit, or building).
      - `city`
        City, district, suburb, town, or village.
      - `postal_code`
        ZIP or postal code.
      - `state`
        State, county, province, or region.

- `businessName`
  The business name as configured in the Business Public Details settings of your Stripe account.

- `canConfirm`
  Whether the Checkout Session is ready to confirm. This value is `false` while data that Checkout or mounted Elements must collect is missing or invalid. In Stripe.js `endive` or later, it's also `false` when a confirmation is in progress, or an asynchronous update is pending. Use this field to indicate to your customer if they can proceed, such as disabling the pay button.

- `currency`
  Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in
lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md).

- `currencyOptions`
  The currency options available on the Checkout Session when using [Adaptive Pricing](https://docs.stripe.com/checkout/custom-checkout/adaptive-pricing.md).
    - `amount`
      A formatted string representing the total amount in the source currency, including currency symbols.
    - `minorUnitsAmount`
      An integer representing the total amount in the source currency in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `currency`
      Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase.
    - `currencyConversion`
      Currency conversion details. This is only present for the customer currency.
      - `fxRate`
        The exchange rate used to convert source currency amounts to customer currency amounts.
      - `sourceCurrency`
        The creation currency of the Checkout Session before localization.

- `discountAmounts`
  The aggregate amounts calculated per discount for all line items.
    - `amount`
      A formatted string representing the discount amount, including currency symbols.
    - `minorUnitsAmount`
      An integer representing the discount amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `displayName`
      A user-facing description of the discount.
    - `promotionCode`
      The customer-facing promotion code that was used to apply this discount, if any.
    - `recurring`
      Details of how the discount applies to recurring payments.
      - `type`
        One of `forever` or `repeating`.
* `forever`: Applies to all charges from a subscription with this coupon applied.
* `repeating`: Applies to charges in the first `durationInMonths` months from a subscription with this coupon applied.
      - `durationInMonths`
        If `type` is `repeating`, the number of months the coupon applies. Omitted otherwise.
    - `percentOff`
      An integer representing the discount amount as a percentage.
    - `amountOff`
      The configured fixed discount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal), in the active currency when a corresponding configured amount is available. This differs from `amount` and `minorUnitsAmount`, which describe the discount actually applied to the current total. For example, a fixed coupon can retain `amountOff` while the applied discount is zero during a free trial. This field is omitted when no configured fixed amount is available.

- `email`
  The Customer's email address.

- `lastPaymentError`
  The error encountered the last time the Checkout Session was confirmed.
    - `message`
      An error message to be displayed to the customer.

- `lineItems`
  A list of items the customer is purchasing.
    - `id`
      Unique identifier for the object.
    - `priceId`
      The ID of the Price or Plan backing the line item.
    - `subtotal`
      Total before any discounts or exclusive taxes are applied.
      - `amount`
        A formatted string representing the subtotal amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the subtotal amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `discount`
      Total discount amount. A positive number reduces the amount to be paid.
      - `amount`
        A formatted string representing the discount amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the discount amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `taxExclusive`
      Total amount of exclusive tax (tax that is collected in addition to the subtotal).
      - `amount`
        A formatted string representing the exclusive tax amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the exclusive tax amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `taxInclusive`
      Total amount of inclusive tax (tax that is already included in the subtotal).
      - `amount`
        A formatted string representing the inclusive tax amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the inclusive tax amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `total`
      Total amount for this line item, including discounts and tax.
      - `amount`
        A formatted string representing the total amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the total amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `unitAmount`
      The amount representing the cost of a single unit of the item.
      - `amount`
        A formatted string representing the unit amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the unit amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `unitAmountDecimal`
      The unit amount of the line item in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal), with sub-cent precision. Use this field instead of `unitAmount` when dealing with sub-cent pricing (for example, usage-based billing). For sub-cent prices, `unitAmount.minorUnitsAmount` rounds to `0`, so `unitAmountDecimal` preserves the exact decimal value (for example, `0.005` for a price of 0.00005 USD).
      - `amount`
        A formatted string representing the unit amount with sub-cent precision, including currency symbols.
      - `minorUnitsAmount`
        A number representing the unit amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) with sub-cent precision (for example, `0.5` for half a cent). Unlike `unitAmount.minorUnitsAmount`, this value can be a decimal.
    - `unitLabel`
      A label that represents the unit of this line item. Specify `unitLabel` in
[productData.unit_label](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-line_items-price_data-product_data-unit_label)
when creating the Checkout Session or when creating the Product's
[unit_label](https://docs.stripe.com/api/products/object.md#product_object-unit_label) field.
    - `description`
      An arbitrary string attached to the object. Often useful for displaying to users.
    - `name`
      The item's name, meant to be displayable to users.
    - `images`
      An array of image URLs for the line item. Specify [images](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-line_items-price_data-product_data-images) on the Product when creating the Checkout Session.
    - `quantity`
      The quantity of products being purchased.
    - `isRemovable`
      Whether the customer can remove the line item.
    - `discountAmounts`
      The amount of discount calculated per discount for this line item.
      - `amount`
        A formatted string representing the discount amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the discount amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
      - `displayName`
        A user-facing description of the discount.
      - `promotionCode`
        The customer-facing promotion code that was used to apply this discount, if any.
      - `recurring`
        Details of how the discount applies to recurring payments.
        - `type`
          One of `forever` or `repeating`.
* `forever`: Applies to all charges from a subscription with this coupon applied.
* `repeating`: Applies to charges in the first `durationInMonths` months from a subscription with this coupon applied.
        - `durationInMonths`
          If `type` is `repeating`, the number of months the coupon applies. Omitted otherwise.
      - `percentOff`
        An integer representing the discount amount as a percentage.
      - `amountOff`
        The configured fixed discount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal), in the active currency when a corresponding configured amount is available. This differs from `amount` and `minorUnitsAmount`, which describe the discount actually applied to the current total. For example, a fixed coupon can retain `amountOff` while the applied discount is zero during a free trial. This field is omitted when no configured fixed amount is available.
    - `taxAmounts`
      The amount of tax calculated per tax rate for this line item.
      - `amount`
        A formatted string representing the tax amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the tax amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
      - `inclusive`
        Whether this tax amount is [inclusive or exclusive](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior.md#tax-behavior).
      - `displayName`
        A user-facing description of the tax.
      - `percentage`
        The tax rate percentage. This value is absent for flat-amount tax rates.
    - `recurring`
      The recurring components of a price such as `interval` and `intervalCount`.
      - `interval`
        Specifies billing frequency. Either `day`, `week`, `month`, or `year`.
      - `intervalCount`
        The number of intervals between subscription billings. For
example, `interval=month` and `intervalCount=3` bills
every 3 months.
      - `usageType`
        One of `licensed` or `metered`. `licensed` automatically
bills the quantity set when adding it to a subscription.
`metered` aggregates the total usage based on usage records.
    - `adjustableQuantity`
      Configuration for the customer to adjust this item's quantity during Checkout. This value is `null` when the customer can't adjust the quantity.
      - `maximum`
        The maximum quantity the customer can purchase.
      - `minimum`
        The minimum quantity the customer can purchase.

- `livemode`
  Has the value `true` if the object exists in live mode or the value `false` if the object exists in a sandbox.

- `minorUnitsAmountDivisor`
  The factor used to convert between minor and major currency units.

This value represents the number of minor currency units per one major unit. For example, in USD, where cents are the minor unit, the divisor is 100.  In JPY, which has no minor units, the divisor is 1.

- `nameCollection`
  Names collected from the customer. This value is `null` if [name_collection](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-name_collection) is not configured on the Checkout Session.
    - `individualName`
      The customer's individual name.
    - `businessName`
      The customer's business name.

- `phoneNumber`
  The Customer's phone number.

- `recurring`
  Details about recurring payments set up by the Checkout Session.
    - `interval`
      Specifies billing frequency. Either `day`, `week`, `month`, or `year`.
    - `intervalCount`
      The number of intervals between subscription billings. For
example, `interval=month` and `intervalCount=3` bills every 3
months.
    - `dueNext`
      Details about the next scheduled recurring payment.
      - `subtotal`
        Total before any discounts or exclusive taxes are applied.
        - `amount`
          A formatted string representing the subtotal amount, including currency symbols.
        - `minorUnitsAmount`
          An integer representing the subtotal amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
      - `discount`
        Total discount amount. A positive number reduces the amount to be paid.
        - `amount`
          A formatted string representing the discount amount, including currency symbols.
        - `minorUnitsAmount`
          An integer representing the discount amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
      - `taxExclusive`
        Total amount of exclusive tax (tax that is collected in addition to the subtotal).
        - `amount`
          A formatted string representing the exclusive tax amount, including currency symbols.
        - `minorUnitsAmount`
          An integer representing the exclusive tax amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
      - `taxInclusive`
        Total amount of inclusive tax (tax that is already included in the subtotal).
        - `amount`
          A formatted string representing the inclusive tax amount, including currency symbols.
        - `minorUnitsAmount`
          An integer representing the inclusive tax amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
      - `total`
        Total computed amount, including discounts and tax.
        - `amount`
          A formatted string representing the total amount, including currency symbols.
        - `minorUnitsAmount`
          An integer representing the total amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
      - `billingCycleAnchor`
        A future Unix timestamp to anchor the subscription's billing
cycle. The anchor is the reference point that aligns future
billing cycle dates. If not present, the subscription starts immediately.
    - `trial`
      Details about a free trial, if there is one.
      - `trialEnd`
        Unix timestamp representing the end of the trial period the
customer will get before being charged for the first time.
      - `trialPeriodDays`
        Integer representing the number of trial period days before the customer is charged for the first time.
    - `isProrated`
      When true, the amount to be collected today is a prorated
amount for a partial billing period, such as when using
[billing_cycle_anchor](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-subscription_data-billing_cycle_anchor).

- `savedPaymentMethods`
  An array of payment methods attached to the Customer.
    - `id`
      ID of the PaymentMethod object
    - `type`
      The [type](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-type) of the PaymentMethod
    - `billingDetails`
      Billing information associated with the PaymentMethod that may be used or required by particular types of payment methods.
      - `email`
        Email address.
      - `phone`
        Billing phone number (including extension).
      - `name`
        Full name.
      - `address`
        Address.
        - `country`
          Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
        - `line1`
          Address line 1 (e.g., street, PO Box, or company name).
        - `line2`
          Address line 2 (e.g., apartment, suite, unit, or building).
        - `city`
          City, district, suburb, town, or village.
        - `postal_code`
          ZIP or postal code.
        - `state`
          State, county, province, or region.
    - `card`
      If this is a `card` PaymentMethod, this hash contains the user's card details.
      - `brand`
        The brand to use when displaying the card, this accounts for customer's brand choice on dual-branded cards.
Can be american_express, cartes_bancaires, diners_club, discover, eftpos_australia, interac, jcb, mastercard, union_pay, visa,
or other and may contain more values in the future.
      - `expMonth`
        Two-digit number representing the card's expiration month.
      - `expYear`
        Four-digit number representing the card's expiration year.
      - `last4`
        The last four digits of the card.
    - `usBankAccount`
      US bank account details. Present only when `type` is `us_bank_account`; otherwise, this field is omitted.
      - `accountHolderType`
        The type of account holder. One of `individual` or `company`.
      - `accountType`
        The type of bank account. One of `checking` or `savings`.
      - `bankName`
        The name of the bank.
      - `last4`
        The last four digits of the bank account number.
    - `sepaDebit`
      SEPA Direct Debit details. Present only when `type` is `sepa_debit`; otherwise, this field is omitted.
      - `bankCode`
        The bank code of the bank account.
      - `branchCode`
        The branch code of the bank account.
      - `country`
        The two-letter country code of the bank account ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
      - `last4`
        The last four digits of the bank account number.
    - `bacsDebit`
      Bacs Direct Debit details. Present only when `type` is `bacs_debit`; otherwise, this field is omitted.
      - `last4`
        The last four digits of the bank account number.
      - `sortCode`
        The sort code of the bank account.
    - `auBecsDebit`
      BECS Direct Debit details. Present only when `type` is `au_becs_debit`; otherwise, this field is omitted.
      - `bsbNumber`
        The Bank State Branch (BSB) number of the bank account.
      - `last4`
        The last four digits of the bank account number.
    - `nzBankAccount`
      New Zealand bank account details. Present only when `type` is `nz_bank_account`; otherwise, this field is omitted.
      - `accountHolderName`
        The name of the account holder.
      - `bankCode`
        The bank code of the bank account.
      - `bankName`
        The name of the bank.
      - `branchCode`
        The branch code of the bank account.
      - `last4`
        The last four digits of the bank account number.
      - `suffix`
        The suffix of the bank account number.
    - `cardArt`
      Card art details. Present only when `type` is `card` and card art is available; otherwise, this field is omitted.
      - `cardArtUrl`
        The URL of the card art image.
      - `programName`
        The name of the card program associated with the card art.

- `shipping`
  The selected shipping option, if any.
    - `shippingOption`
      Details of the selected shipping option.
      - `id`
        Unique identifier for the object.
      - `amount`
        A formatted string representing the shipping amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the shipping amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
      - `currency`
        Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase.
      - `displayName`
        A user-facing description of the shipping option.
      - `deliveryEstimate`
        The estimated range for how long shipping will take.
        - `maximum`
          The upper bound of the estimated range. If empty, represents no upper bound i.e., infinite.
          - `unit`
            A unit of time. Either `business_day`, `day`, `hour`, `week`, or `month`.
          - `value`
            Must be greater than 0.
        - `minimum`
          The lower bound of the estimated range. If empty, represents no lower bound.
          - `unit`
            A unit of time. Either `business_day`, `day`, `hour`, `week`, or `month`.
          - `value`
            Must be greater than 0.
    - `taxAmounts`
      The amount of tax calculated per tax rate for shipping costs.
      - `amount`
        A formatted string representing the tax amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the tax amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
      - `inclusive`
        Whether this tax amount is [inclusive or exclusive](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior.md#tax-behavior).
      - `displayName`
        A user-facing description of the tax.
      - `percentage`
        The tax rate percentage. This value is absent for flat-amount tax rates.

- `shippingAddress`
  Shipping address of the Customer.
    - `name`
      Full name.
    - `address`
      Address.
      - `country`
        Two-letter country code ([ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2)).
      - `line1`
        Address line 1 (e.g., street, PO Box, or company name).
      - `line2`
        Address line 2 (e.g., apartment, suite, unit, or building).
      - `city`
        City, district, suburb, town, or village.
      - `postal_code`
        ZIP or postal code.
      - `state`
        State, county, province, or region.

- `shippingOptions`
  The list of shipping options that can be selected.
    - `id`
      Unique identifier for the object.
    - `amount`
      A formatted string representing the shipping amount, including currency symbols.
    - `minorUnitsAmount`
      An integer representing the shipping amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `currency`
      Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase.
    - `displayName`
      A user-facing description of the shipping option.
    - `deliveryEstimate`
      The estimated range for how long shipping will take.
      - `maximum`
        The upper bound of the estimated range. If empty, represents no upper bound i.e., infinite.
        - `unit`
          A unit of time. Either `business_day`, `day`, `hour`, `week`, or `month`.
        - `value`
          Must be greater than 0.
      - `minimum`
        The lower bound of the estimated range. If empty, represents no lower bound.
        - `unit`
          A unit of time. Either `business_day`, `day`, `hour`, `week`, or `month`.
        - `value`
          Must be greater than 0.

- `status`
  Status of the Checkout Session.
    - `type`
      One of `open`, `expired`, or `complete`.
* `open`: The Checkout Session is still in progress.
* `expired`: The Checkout Session has expired. No further processing will occur.
* `complete`: The Checkout Session is complete. Payment processing may still be in progress.
    - `paymentStatus`
      One of `paid`, `unpaid`, or `no_payment_required`. Only present when `type=complete`.
* `paid`: The payment funds are available in your account.
* `unpaid`: The payment funds are not yet available in your account.
* `no_payment_required`: The payment is delayed to a future date, or the Checkout Session is in setup mode and doesn't require a payment at this time.

- `tax`
  Details about the tax computation status.
    - `status`
      One of `ready`, `requires_shipping_address`, or `requires_billing_address`.
* `ready`: The final tax amount is computed, and the session is ready for confirmation.
* `requires_shipping_address`: A shipping address must be provided to calculate tax.
* `requires_billing_address`: A billing address must be provided to calculate tax.
    - `automaticTax`
      Details about the automatic tax settings of the Checkout Session.
      - `enabled`
        Whether automatic tax is enabled on the Checkout Session. The
other fields in this hash are `null` when automatic tax is
disabled.
      - `exempt`
        One of `none`, `exempt`, or `reverse`. This value is `null` if
automatic tax is disabled, or if the Customer hasn't provided
enough address information to determine their tax exemption.
* `none`: The Customer isn't exempt from tax.
* `exempt`: The Customer is exempt from tax.
* `reverse`: The Customer is subject to the [reverse charge mechanism](https://docs.stripe.com/tax/zero-tax.md#reverse-charges), so tax is accounted for by the Customer.
      - `addressSource`
        One of `billing`, `shipping`, or `customer`, indicating which
address is used to calculate tax. This value is `null` if
automatic tax is disabled.
* `billing`: Tax is calculated from the billing address collected during this Checkout Session.
* `shipping`: Tax is calculated from the shipping address collected during this Checkout Session.
* `customer`: Tax is calculated from the address saved on the Customer.

- `taxAmounts`
  The aggregate amounts calculated per tax rate for all line
items. This value is `null` if tax has not yet been computed,
i.e. the Customer's address has not been collected yet.
    - `amount`
      A formatted string representing the tax amount, including currency symbols.
    - `minorUnitsAmount`
      An integer representing the tax amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `inclusive`
      Whether this tax amount is [inclusive or exclusive](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior.md#tax-behavior).
    - `displayName`
      A user-facing description of the tax.
    - `percentage`
      The tax rate percentage. This value is absent for flat-amount tax rates.

- `taxIdInfo`
  The Customer's tax ID collection information. This value is `null` if no tax ID information is available.
    - `businessName`
      The Customer's business name associated with tax ID collection.
    - `taxId`
      The Customer's tax ID.
      - `type`
        One of [the supported tax ID types](https://docs.stripe.com/tax/checkout/tax-ids?payment-ui=embedded-components.md#supported-types).
      - `value`
        The value of the tax ID.

- `total`
  Tax and discount details for the computed total amount. Use this
field to render an amount breakdown to your customer, such as in an
order summary.
    - `subtotal`
      The total amount of line items, excluding tax, discounts, and shipping.
      - `amount`
        A formatted string representing the subtotal amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the subtotal amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `taxExclusive`
      The sum of all [exclusive](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior.md#tax-behavior) tax amounts
      - `amount`
        A formatted string representing the exclusive tax amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the exclusive tax amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `taxInclusive`
      The sum of all [inclusive](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior.md#tax-behavior) tax amounts
      - `amount`
        A formatted string representing the inclusive tax amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the inclusive tax amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `shippingRate`
      The sum of all shipping amounts.
      - `amount`
        A formatted string representing the total shipping amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the total shipping amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `discount`
      The sum of all the discounts. A positive number reduces the amount to be paid.
      - `amount`
        A formatted string representing the discount amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the discount amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `total`
      Total computed amount, including discounts, tax.
      - `amount`
        A formatted string representing the total amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the total amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `appliedBalance`
      Total amount of [customer credit balance](https://docs.stripe.com/billing/customer/balance.md) to be applied to the payment. A positive number increases the amount to be paid, and a negative number decreases the amount to be paid.
      - `amount`
        A formatted string representing the applied customer balance amount, including currency symbols.
      - `minorUnitsAmount`
        An integer representing the applied customer balance amount in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (e.g., 100 cents to charge $1.00 or 100 to charge ¥100, a zero-decimal currency).
    - `balanceAppliedToNextInvoice`
      When true, no payment will be collected immediately. Instead, the amount due will be added to the Customer's next invoice. This can happen when the amount due today is less than the [minimum chargeable amount](https://docs.stripe.com/currencies.md#minimum-and-maximum-charge-amounts).

### Example

```title
Call useCheckout hook
```
