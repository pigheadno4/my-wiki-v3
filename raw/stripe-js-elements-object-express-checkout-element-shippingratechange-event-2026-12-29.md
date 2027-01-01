<!-- Source URL: https://docs.stripe.com/js/elements_object/express_checkout_element_shippingratechange_event -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Shippingratechange event

`expressCheckoutElement.on(event: string, handler: function)`

The `shippingratechange` event is triggered from an Express Checkout Element whenever the customer selects a new shipping rate in the payment interface.

This event is not available for Elements with Checkout Sessions (EwCS integrations). When using an Express Checkout Element with a Checkout Session, shipping rate changes are managed through the Checkout Session itself. You can update the session on your server after the customer completes their payment rather than responding to this event during the payment flow.

- `event`
  The name of the event.
In this case, `shippingratechange`.

- `handler`
  A callback function `handler(event) => void` you provide that's
called after the event is fired. After it's called, it passes an event object
with the following properties:
    - `elementType`
      The type of element the event is fired from, which is `expressCheckout` in this case.
    - `resolve`
      A function `resolve(payload) => void` that's called if the customer's shipping rate is valid.
      - `applePay`
        Specify Apple Pay specific options. These are passed through to the Apple Pay API.
        - `recurringPaymentRequest`
          Specify a recurring payment request. See the [Apple Pay documentation](https://developer.apple.com/documentation/applepayontheweb/applepayrecurringpaymentrequest) for more details.
          - `paymentDescription`
          - `managementURL`
          - `regularBilling`
            - `amount`
            - `label`
            - `recurringPaymentStartDate`
            - `recurringPaymentEndDate`
            - `recurringPaymentIntervalUnit`
            - `recurringPaymentIntervalCount`
          - `trialBilling`
            - `amount`
            - `label`
            - `recurringPaymentStartDate`
            - `recurringPaymentEndDate`
            - `recurringPaymentIntervalUnit`
            - `recurringPaymentIntervalCount`
        - `deferredPaymentRequest`
          Specify a deferred payment request. See the [Apple Pay documentation](https://developer.apple.com/documentation/applepayontheweb/applepaydeferredpaymentrequest) for more details.
          - `paymentDescription`
          - `managementURL`
          - `deferredBilling`
            - `amount`
            - `amountType`
              Indicates whether the billing amount is known at request time. When set to 'final', the Apple Pay payment sheet shows the configured amount.
            - `label`
            - `deferredPaymentDate`
          - `freeCancellationDate`
            If set, you must also supply a freeCancellationDateTimeZone.
          - `freeCancellationDateTimeZone`
            If set, you must also supply a freeCancellationDate.

These are [tz](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) timezones such as `America/Los_Angeles`, `Europe/Dublin`, and `Asia/Singapore`.
        - `automaticReloadPaymentRequest`
          Specify an automatic reload payment request. See the [Apple Pay documentation](https://developer.apple.com/documentation/applepayontheweb/applepayautomaticreloadpaymentrequest) for more details.
          - `paymentDescription`
          - `managementURL`
          - `automaticReloadBilling`
            - `amount`
            - `label`
            - `automaticReloadPaymentThresholdAmount`
      - `lineItems`
        An array of LineItem objects. These LineItems are shown as line items in the payment interface, if line items are supported.
        - `name`
          The name of the line item surfaced to the customer in the payment interface.
        - `amount`
          The amount in the currency's subunit (for example, cents, yen, etc.).
      - `shippingRates`
        An array of ShippingRate objects. The first shipping rate listed appears in the payment interface as the default option.

PayPal will display only the first 10 shipping rates provided.
        - `id`
          Unique identifier for the object.
        - `amount`
          The amount to charge for shipping.
        - `displayName`
          The name of the shipping rate, displayed to the customer in the payment interface.
        - `deliveryEstimate`
          The estimated range for how long shipping takes, displayed to the customer in the payment interface.
We recommended using the object format, but you can use a string instead.
          - `maximum`
            The upper bound of the estimated range. If empty, it represents no upper bound (for example, infinite).
            - `unit`
              A unit of time.
            - `value`
              Must be greater than 0.
          - `minimum`
            The lower bound of the estimated range. If empty, it represents no lower bound.
            - `unit`
              A unit of time.
            - `value`
              Must be greater than 0.
    - `reject`
      A function `reject() => void` that's called if the customer's shipping rate is invalid.
    - `shippingRate`
      The shipping rate selected by the customer.
      - `id`
        Unique identifier for the object.
      - `amount`
        The amount to charge for shipping.
      - `displayName`
        The name of the shipping rate, displayed to the customer in the payment interface.
      - `deliveryEstimate`
        The estimated range for how long shipping takes, displayed to the customer in the payment interface.
We recommended using the object format, but you can use a string instead.
        - `maximum`
          The upper bound of the estimated range. If empty, it represents no upper bound (for example, infinite).
          - `unit`
            A unit of time.
          - `value`
            Must be greater than 0.
        - `minimum`
          The lower bound of the estimated range. If empty, it represents no lower bound.
          - `unit`
            A unit of time.
          - `value`
            Must be greater than 0.

### Example

```title
Handle 'shippingratechange' event
```
