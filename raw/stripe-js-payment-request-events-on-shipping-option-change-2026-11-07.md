<!-- Source URL: https://docs.stripe.com/js/payment_request/events/on_shipping_option_change -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Shipping option change event

`paymentRequest.on(event: string, handler: function)`

The `shippingoptionchange` event is emitted from a [PaymentRequest](https://docs.stripe.com/js/payment_request.md) whenever the customer selects a new shipping option in the browser's payment interface.

- `event`
  The name of the event. In this case, `shippingoptionchange`.

- `handler`
  `handler(event) => void` is a **callback function** that you provide that will be called when the event is fired.

When called it will be passed an event object with the following properties:
    - `updateWith`
      `updateWith(updateDetails) => void` is a Stripe.js provided function that is called with an [UpdateDetails](https://docs.stripe.com/js/appendix/update_details.md) object to merge your updates into the current `PaymentRequest` object.
Note that if you subscribe to `shippingoptionchange` events, then you must call `updateWith` within 30 seconds.
    - `shippingOption`
      The customer's selected [ShippingOption](https://docs.stripe.com/js/appendix/shipping_option.md).

### Example

```title
Handle 'shippingoptionchange' event
```
