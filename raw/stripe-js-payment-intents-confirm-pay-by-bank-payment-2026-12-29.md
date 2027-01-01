<!-- Source URL: https://docs.stripe.com/js/payment_intents/confirm_pay_by_bank_payment -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Confirm a Pay by Bank payment

`stripe.confirmPayByBankPayment(clientSecret: string, data?: object, options?: object)`

Use `stripe.confirmPayByBankPayment` in the [Pay by Bank Payments with Payment Methods](https://docs.stripe.com/payments/pay-by-bank.md) flow when the customer submits your payment form.
When called, it confirms the `PaymentIntent` with `data` you provide. It then automatically redirects the customer to authorize the transaction.
After authorization is complete, the customer is redirected back to your specified `return_url`.

When you confirm a `PaymentIntent`, it needs to have an attached [PaymentMethod](https://docs.stripe.com/api/payment_methods.md).
In addition to confirming the `PaymentIntent`, this method can automatically create and attach a new `PaymentMethod` for you.
If you have already attached a `PaymentMethod` you can call this method without providing any additional data.
These use cases are detailed in the sections that follow.

> Be aware that `stripe.confirmPayByBankPayment` might take several seconds to complete.
> During that time, disable your form from being resubmitted and show a waiting indicator like a spinner.
> If you receive an error result, show that error to the customer, re-enable the form, and hide the waiting indicator.

- `clientSecret`
  The [client secret](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-client_secret) of the `PaymentIntent`.

- `data`
  Data to be sent with the request.
Refer to the [Payment Intents API](https://docs.stripe.com/api/payment_intents/confirm.md) for a full list of parameters.
    - `payment_method`
      Either the `id` of an existing [PaymentMethod](https://docs.stripe.com/api/payment_methods.md), or an object containing data to create a `PaymentMethod` with.
See the use case sections below for details.
    - `return_url`
      The url your customer will be directed to after they complete authentication.

- `options`
  An options object to control the behavior of this method.
    - `handleActions`
      Set this to `false` if you want to [manually handle the authorization redirect](https://docs.stripe.com/payments/pay-by-bank/accept-a-payment.md?payment-ui=elements&api-integration=paymentintents).
Default is `true`.

### with an existing PaymentMethod

### Example

```title
Confirm with an existing PaymentMethod
```

### Example

```title
Confirm a Pay by Bank payment
```
