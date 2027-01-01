<!-- Source URL: https://docs.stripe.com/js/payment_intents/confirm_wechat_pay_payment -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Confirm a WeChat Pay payment

`stripe.confirmWechatPayPayment(clientSecret: string, data?: object, options?: object)`

Use `stripe.confirmWechatPayPayment` in the WeChat Pay payment method creation flow when the customer submits your payment form.
When called, it will confirm the [PaymentIntent](https://docs.stripe.com/api/payment_intents.md) with `data` you provide and handle the [NextAction](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-next_action) for the customer to authorize the payment.
When you confirm a `PaymentIntent`, it needs to have an attached [PaymentMethod](https://docs.stripe.com/api/payment_methods.md).
In addition to confirming the `PaymentIntent`, this method can automatically create and attach a new `PaymentMethod` for you.
If you have already attached a `PaymentMethod`, pass its ID as `payment_method` along with `payment_method_options.wechat_pay.client`.
These use cases are detailed in the sections that follow.

> Note that `stripe.confirmWechatPayPayment` may take several seconds to complete and display the QR code.
> During that time, you should disable your form from being resubmitted and show a waiting indicator like a spinner.
> If you receive an error result, you should be sure to show that error to the customer, re-enable the form, and hide the waiting indicator.

- `clientSecret`
  The [client secret](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-client_secret) of the `PaymentIntent`.

- `data`
  Data to be sent with the request.
Refer to the [Payment Intents API](https://docs.stripe.com/api/payment_intents/confirm.md) for a full list of parameters.
    - `payment_method`
      Either the `id` of an existing [PaymentMethod](https://docs.stripe.com/api/payment_methods.md), or an object containing data to create a `PaymentMethod` with.
See the use case sections below for details.
    - `payment_method_options`
      Payment method-specific configuration for this confirmation.
      - `wechat_pay`
        Configuration for the WeChat Pay payment.
        - `client`
          The client type the customer pays from. Set this to `web`.

- `options`
  An options object to control the behavior of this method.
    - `handleActions`
      Set this to `false` if you would like to [handle displaying the WeChat Pay QR code yourself](https://docs.stripe.com/payments/wechat-pay/accept-a-payment?platform=web.md#submit-payment).

### Without an existing payment method

### Data argument properties

- `payment_method`
  Pass payment method billing details.
    - `billing_details`
      The [billing_details](https://docs.stripe.com/api/payment_methods/create.md#create_payment_method-billing_details) associated with the payment method.

### Example

```title
Confirm without existing payment method
```

### With an existing payment method

### Data argument properties

- `payment_method`
  The `id` of an existing `PaymentMethod`.

### Example

```title
Confirm with existing payment method
```

### With an attached PaymentMethod

### Example

```title
Confirm with an attached PaymentMethod
```

### Example

```title
Confirm a WeChat Pay payment
```
