<!-- Source URL: https://docs.stripe.com/api/invoice-payment/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The Invoice Payment object

### The Invoice Payment object

```json
{
  "id": "inpay_1M3USa2eZvKYlo2CBjuwbq0N",
  "object": "invoice_payment",
  "amount_paid": 2000,
  "amount_requested": 2000,
  "created": 1391288554,
  "currency": "usd",
  "invoice": "in_103Q0w2eZvKYlo2C5PYwf6Wf",
  "is_default": true,
  "livemode": false,
  "payment": {
    "type": "payment_intent",
    "payment_intent": "pi_103Q0w2eZvKYlo2C364X582Z"
  },
  "status": "paid",
  "status_transitions": {
    "canceled_at": null,
    "paid_at": 1391288554
  }
}
```

## Attributes

- `id` (string)
  Unique identifier for the object.

- `object` (string, value is "invoice_payment")
  String representing the object’s type. Objects of the same type share the same value.

- `amount_paid` (integer, nullable)
  Amount that was actually paid for this invoice, in the smallest currency unit. This field is null until the payment is `paid`. This amount can be less than the `amount_requested` if the PaymentIntent’s `amount_received` is not sufficient to pay all of the invoices that it is attached to.

- `amount_requested` (integer)
  Amount intended to be paid toward this invoice, in the smallest currency unit

- `created` (timestamp)
  Time at which the object was created. Measured in seconds since the Unix epoch.

- `currency` (string)
  Three-letter [ISO currency code](https://www.iso.org/iso-4217-currency-codes.html), in lowercase. Must be a [supported currency](https://docs.stripe.com/currencies.md).

- `invoice` (string, expandable (can be expanded into an object with the `expand` request parameter))
  The invoice that was paid.

- `is_default` (boolean)
  Stripe automatically creates a default InvoicePayment when the invoice is finalized, and keeps it synchronized with the invoice’s `amount_remaining`. The PaymentIntent associated with the default payment can’t be edited or canceled directly.

- `livemode` (boolean)
  If the object exists in live mode, the value is `true`. Otherwise, the value is `false`, including for objects in a sandbox.

- [`payment`](https://docs.stripe.com/api/invoice-payment/object.md?query=payment) (object)
  The details on the payment.

- `status` (string)
  The status of the payment, one of `open`, `paid`, or `canceled`.

- [`status_transitions`](https://docs.stripe.com/api/invoice-payment/object.md?query=status_transitions) (object)
  The timestamps when the payment’s status was updated.
