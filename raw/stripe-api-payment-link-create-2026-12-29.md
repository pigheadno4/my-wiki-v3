<!-- Source URL: https://docs.stripe.com/api/payment-link/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create a payment link

Creates a payment link.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createPrice
POST /v1/prices {"currency":"usd","unit_amount":1000,"recurring":{"interval":"month"},"product_data":{"name":"Gold Plan"}}

## Request

```curl
curl https://api.stripe.com/v1/payment_links \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "line_items[0][price]={{PRICE_ID}}" \
  -d "line_items[0][quantity]=1"
```

### Response

```json
{
  "id": "plink_1MoC3ULkdIwHu7ixZjtGpVl2",
  "object": "payment_link",
  "active": true,
  "after_completion": {
    "hosted_confirmation": {
      "custom_message": null
    },
    "type": "hosted_confirmation"
  },
  "allow_promotion_codes": false,
  "application_fee_amount": null,
  "application_fee_percent": null,
  "automatic_tax": {
    "enabled": false,
    "liability": null
  },
  "billing_address_collection": "auto",
  "consent_collection": null,
  "currency": "usd",
  "custom_fields": [],
  "custom_text": {
    "shipping_address": null,
    "submit": null
  },
  "customer_creation": "if_required",
  "invoice_creation": {
    "enabled": false,
    "invoice_data": {
      "account_tax_ids": null,
      "custom_fields": null,
      "description": null,
      "footer": null,
      "issuer": null,
      "metadata": {},
      "rendering_options": null
    }
  },
  "livemode": false,
  "metadata": {},
  "on_behalf_of": null,
  "payment_intent_data": null,
  "payment_method_collection": "always",
  "payment_method_types": null,
  "phone_number_collection": {
    "enabled": false
  },
  "shipping_address_collection": null,
  "shipping_options": [],
  "submit_type": "auto",
  "subscription_data": {
    "description": null,
    "invoice_settings": {
      "issuer": {
        "type": "self"
      }
    },
    "trial_period_days": null
  },
  "tax_id_collection": {
    "enabled": false
  },
  "transfer_data": null,
  "url": "https://buy.stripe.com/test_cN25nr0iZ7bUa7meUY"
}
```

## Parameters

- [`line_items`](https://docs.stripe.com/api/payment-link/create.md?query=line_items) (array of objects, required)
  The line items representing what is being sold. Each line item represents an item being sold. Up to 20 line items are supported.

- [`after_completion`](https://docs.stripe.com/api/payment-link/create.md?query=after_completion) (object, optional)
  Behavior after the purchase is complete.

- `allow_promotion_codes` (boolean, optional)
  Enables user redeemable promotion codes.

- `application_fee_amount` (integer, optional)
  The amount of the application fee (if any) that will be requested to be applied to the payment and transferred to the application owner’s Stripe account. Can only be applied when there are no line items with recurring prices.

- `application_fee_percent` (number, optional)
  A non-negative decimal between 0 and 100, with at most two decimal places. This represents the percentage of the subscription invoice total that will be transferred to the application owner’s Stripe account. There must be at least 1 line item with a recurring price to use this field.

- [`automatic_tax`](https://docs.stripe.com/api/payment-link/create.md?query=automatic_tax) (object, optional)
  Configuration for automatic tax collection.

- `billing_address_collection` (enum, optional)
  Configuration for collecting the customer’s billing address. Defaults to `auto`.
Possible enum values:
  - `auto`
    Checkout will only collect the billing address when necessary. When using [automatic_tax](https://docs.stripe.com/api/checkout/sessions/object.md#checkout_session_object-automatic_tax-enabled), Checkout will collect the minimum number of fields required for tax calculation.

  - `required`
    Checkout will always collect the customer’s billing address.

- [`consent_collection`](https://docs.stripe.com/api/payment-link/create.md?query=consent_collection) (object, optional)
  Configure fields to gather active consent from customers.

- `currency` (enum, optional)
  Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md) and supported by each line item’s price.

- [`custom_fields`](https://docs.stripe.com/api/payment-link/create.md?query=custom_fields) (array of objects, optional)
  Collect additional information from your customer using custom fields. Up to 3 fields are supported. You can’t set this parameter if `ui_mode` is `elements`.

- [`custom_text`](https://docs.stripe.com/api/payment-link/create.md?query=custom_text) (object, optional)
  Display additional text for your customers using custom text. You can’t set this parameter if `ui_mode` is `elements`.

- `customer_creation` (enum, optional)
  Configures whether [checkout sessions](https://docs.stripe.com/api/checkout/sessions.md) created by this payment link create a [Customer](https://docs.stripe.com/api/customers.md).
Possible enum values:
  - `always`
    The Checkout Session will always create a [Customer](https://docs.stripe.com/api/customers.md) when a Session confirmation is attempted.

  - `if_required`
    The Checkout Session will only create a [Customer](https://docs.stripe.com/api/customers.md) if it is required for Session confirmation. Currently, only `subscription` mode Sessions and `payment` mode Sessions with [post-purchase invoices enabled](https://docs.stripe.com/receipts.md#automatically-send-paid-invoices) require a Customer.

- `inactive_message` (string, optional)
  The custom message to be displayed to a customer when a payment link is no longer active.

  The maximum length is 500 characters.

- [`invoice_creation`](https://docs.stripe.com/api/payment-link/create.md?query=invoice_creation) (object, optional)
  Generate a post-purchase Invoice for one-time payments.

- [`managed_payments`](https://docs.stripe.com/api/payment-link/create.md?query=managed_payments) (object, optional)
  Settings for Managed Payments for this Payment Link and resulting [CheckoutSessions](https://docs.stripe.com/api/checkout/sessions/object.md), [PaymentIntents](https://docs.stripe.com/api/payment_intents/object.md), [Invoices](https://docs.stripe.com/api/invoices/object.md), and [Subscriptions](https://docs.stripe.com/api/subscriptions/object.md).

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`. Metadata associated with this Payment Link will automatically be copied to [checkout sessions](https://docs.stripe.com/api/checkout/sessions.md) created by this payment link.

- [`name_collection`](https://docs.stripe.com/api/payment-link/create.md?query=name_collection) (object, optional)
  Controls settings applied for collecting the customer’s name.

- `on_behalf_of` (string, optional)
  The account on behalf of which to charge.

- [`optional_items`](https://docs.stripe.com/api/payment-link/create.md?query=optional_items) (array of objects, optional)
  A list of optional items the customer can add to their order at checkout. Use this parameter to pass one-time or recurring [Prices](https://docs.stripe.com/api/prices.md). There is a maximum of 10 optional items allowed on a payment link, and the existing limits on the number of line items allowed on a payment link apply to the combined number of line items and optional items. There is a maximum of 20 combined line items and optional items.

- [`payment_intent_data`](https://docs.stripe.com/api/payment-link/create.md?query=payment_intent_data) (object, optional)
  A subset of parameters to be passed to PaymentIntent creation for Checkout Sessions in `payment` mode.

- `payment_method_collection` (enum, optional)
  Specify whether Checkout should collect a payment method. When set to `if_required`, Checkout will not collect a payment method when the total due for the session is 0.This may occur if the Checkout Session includes a free trial or a discount.

  Can only be set in `subscription` mode. Defaults to `always`.

  If you’d like information on how to collect a payment method outside of Checkout, read the guide on [configuring subscriptions with a free trial](https://docs.stripe.com/payments/checkout/free-trials.md).
Possible enum values:
  - `always`
    The Checkout Session will always collect a PaymentMethod.

  - `if_required`
    The Checkout Session will only collect a PaymentMethod if there is an amount due.

- [`payment_method_options`](https://docs.stripe.com/api/payment-link/create.md?query=payment_method_options) (object, optional)
  Payment-method-specific configuration.

- `payment_method_types` (array of enums, optional)
  The list of payment method types that customers can use. If no value is passed, Stripe will dynamically show relevant payment methods from your [payment method settings](https://dashboard.stripe.com/settings/payment_methods) (20+ payment methods [supported](https://docs.stripe.com/payments/payment-methods/integration-options.md#payment-method-product-support)).
Possible enum values:
  - `affirm`
  - `afterpay_clearpay`
  - `alipay`
  - `alma`
  - `au_becs_debit`
  - `bacs_debit`
  - `bancontact`
  - `billie`
  - `bizum`
  - `blik`
  - `boleto`
  - `card`
  - `cashapp`
  - `eps`
  - `fpx`
  - `giropay`
  - `grabpay`
  - `ideal`
  - `klarna`
  - `konbini`
  - `link`
  - `mb_way`
  - `mobilepay`
  - `multibanco`
  - `oxxo`
  - `p24`
  - `pay_by_bank`
  - `paynow`
  - `paypal`
  - `paypay`
  - `payto`
  - `pix`
  - `promptpay`
  - `satispay`
  - `scalapay`
  - `sepa_debit`
  - `sequra`
  - `sofort`
  - `sunbit`
  - `swish`
  - `twint`
  - `upi`
  - `us_bank_account`
  - `vipps`
  - `wechat_pay`
  - `wero`
  - `zip`

- [`phone_number_collection`](https://docs.stripe.com/api/payment-link/create.md?query=phone_number_collection) (object, optional)
  Controls phone number collection settings during checkout.

  We recommend that you review your privacy policy and check with your legal contacts.

- [`restrictions`](https://docs.stripe.com/api/payment-link/create.md?query=restrictions) (object, optional)
  Settings that restrict the usage of a payment link.

- [`shipping_address_collection`](https://docs.stripe.com/api/payment-link/create.md?query=shipping_address_collection) (object, optional)
  Configuration for collecting the customer’s shipping address.

- [`shipping_options`](https://docs.stripe.com/api/payment-link/create.md?query=shipping_options) (array of objects, optional)
  The shipping rate options to apply to [checkout sessions](https://docs.stripe.com/api/checkout/sessions.md) created by this payment link.

- `submit_type` (enum, optional)
  Describes the type of transaction being performed in order to customize relevant text on the page, such as the submit button. Changing this value will also affect the hostname in the [url](https://docs.stripe.com/api/payment_links/payment_links/object.md#url) property (example: `donate.stripe.com`).
Possible enum values:
  - `auto`
    Default value. `pay` will used in all scenarios

  - `book`
    Recommended when offering bookings. Submit button includes a ‘Book’ label and URLs use the `book.stripe.com` hostname

  - `donate`
    Recommended when accepting donations. Submit button includes a ‘Donate’ label and URLs use the `donate.stripe.com` hostname

  - `pay`
    Submit button includes a ‘Pay’ label and URLs use the `buy.stripe.com` hostname

  - `subscribe`
    Submit button includes a ‘Subscribe’ label and URLs use the `buy.stripe.com` hostname

- [`subscription_data`](https://docs.stripe.com/api/payment-link/create.md?query=subscription_data) (object, optional)
  When creating a subscription, the specified configuration data will be used. There must be at least one line item with a recurring price to use `subscription_data`.

- [`tax_id_collection`](https://docs.stripe.com/api/payment-link/create.md?query=tax_id_collection) (object, optional)
  Controls tax ID collection during checkout.

- [`transfer_data`](https://docs.stripe.com/api/payment-link/create.md?query=transfer_data) (object, optional)
  The account (if any) the payments will be attributed to for tax reporting, and where funds from each payment will be transferred to.

## Returns

Returns the payment link.
