<!-- Source URL: https://docs.stripe.com/js/payment_request/events/on_cancel -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Cancel event

`paymentRequest.on(event: string, handler: function)`

The `cancel` event is emitted from a [PaymentRequest](https://docs.stripe.com/js/payment_request.md) when the browser‘s payment interface is dismissed.

Note that in some browsers, the payment interface may be dismissed by the customer even after they authorize the payment.
This means that you may receive a `cancel` event on your PaymentRequest object after receiving a `token`, `paymentmethod`, or `source` event.
If you’re using the `cancel` event as a hook for canceling the customer’s order, make sure you also refund the payment that you just created.

- `event`
  The name of the event.
In this case, `cancel`.

- `handler`
  A callback function that you will provide that will be called when the event is fired.

### Example

```title
Handle 'cancel' event
```
