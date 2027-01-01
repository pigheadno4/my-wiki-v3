<!-- Source URL: https://docs.stripe.com/js/deprecated/handle_fpx_payment -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Handle an FPX payment

`stripe.handleFpxPayment(clientSecret: string, element: Element, data?: object)`

*`handleFpxPayment` has been renamed to [confirmFpxPayment](#stripe_confirm_fpx_payment). In addition to the rename, we have slightly modified the arguments. These changes do not affect the behavior of the method. **Starting in Stripe.js `dahlia`**, calling `handleFpxPayment` throws an error.*

Use `stripe.handleFpxPayment` in the [FPX payment method creation](https://docs.stripe.com/stripe-js/elements/fpx-bank.md) flow when the customer selects a bank from the dropdown. It will gather the [bank code](https://docs.stripe.com/payments/fpx/accept-a-payment.md#bank-reference) from the element, along with any other `PaymentIntent` `data` you provide. It will then create an FPX payment method and confirm the `PaymentIntent`.

> Note that `stripe.handleFpxPayment` may take several seconds to complete.
> During that time, you should disable your form from being resubmitted and show a waiting indicator like a spinner.
> If you receive an error result, you should be sure to show that error to the customer, re-enable the form, and hide the waiting indicator.

- `clientSecret`
  The [client secret](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-client_secret) of the `PaymentIntent`.

- `element`
  An `fpxBank` [Element](https://docs.stripe.com/payments/elements.md) that will be used to create a payment method.

- `data`
  A data object to be sent with the request.
    - `return_url`
      The url your customer will be directed to after they complete authentication. Be sure to review the [payment confirmation page requirements](https://docs.stripe.com/payments/fpx/accept-a-payment?payment-ui=elements.md#fpx-requirements).

### Example

```title
Handle an FPX payment
```
