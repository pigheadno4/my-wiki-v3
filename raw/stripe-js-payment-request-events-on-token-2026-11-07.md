<!-- Source URL: https://docs.stripe.com/js/payment_request/events/on_token -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Token event

`paymentRequest.on(event: string, handler: function)`

Stripe.js automatically creates a [Token](https://docs.stripe.com/api/tokens.md) after the customer is done interacting with the browser’s payment interface.
To access the created `Token`, listen for this event.

- `event`
  The name of the event. In this case, `token`.

- `handler`
  A callback function that will be called with a [PaymentResponse](https://docs.stripe.com/js/appendix/payment_response.md) object when the event is fired.
The `PaymentResponse` object will contain a `token` field.

### Example

```title
Handle 'token' event
```
