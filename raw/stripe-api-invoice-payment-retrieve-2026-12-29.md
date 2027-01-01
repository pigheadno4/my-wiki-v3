<!-- Source URL: https://docs.stripe.com/api/invoice-payment/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve an InvoicePayment

Retrieves the invoice payment with the given ID.

## Request

```curl
curl https://api.stripe.com/v1/invoice_payments/{{INVOICE_PAYMENT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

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

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns an [invoice_payment](https://docs.stripe.com/api/invoices/payments.md) object if a valid invoice payment ID was provided. Otherwise, this call raises [an error](https://docs.stripe.com/api/invoice-payment/retrieve.md#errors).
