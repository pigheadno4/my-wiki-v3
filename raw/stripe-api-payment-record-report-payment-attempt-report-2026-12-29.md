<!-- Source URL: https://docs.stripe.com/api/payment-record/report-payment-attempt/report -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Report a payment attempt

Report a new payment attempt on the specified Payment Record. A new payment attempt can only be specified if all other payment attempts are canceled or failed.

## Request

```curl
curl https://api.stripe.com/v1/payment_records/pr_5RV730PrHyAEi/report_payment_attempt \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d initiated_at=1730253425
```

### Response

```json
{
  "id": "pr_5RV730PrHyAEi",
  "object": "payment_record",
  "amount_canceled": {
    "currency": "usd",
    "value": 0
  },
  "amount_failed": {
    "currency": "usd",
    "value": 0
  },
  "amount_guaranteed": {
    "currency": "usd",
    "value": 0
  },
  "amount_refunded": {
    "currency": "usd",
    "value": 0
  },
  "amount_requested": {
    "currency": "usd",
    "value": 1000
  },
  "created": 1730211363,
  "customer_details": null,
  "customer_presence": "on_session",
  "description": "computer software",
  "latest_payment_attempt_record": "par_345kjsi8WE",
  "livemode": true,
  "metadata": {},
  "payment_method_details": {
    "billing_details": null,
    "custom": {
      "display_name": "newpay",
      "type": "custom"
    },
    "payment_method": null,
    "type": "custom"
  },
  "processor_details": {
    "type": "custom",
    "custom": {
      "payment_reference": "npp2358872734k"
    }
  },
  "shipping_details": null
}
```

## Parameters

- `id` (string, required)
  The ID of the Payment Record.

- `initiated_at` (timestamp, required)
  When the reported payment was initiated. Measured in seconds since the Unix epoch.

- [`canceled`](https://docs.stripe.com/api/payment-record/report-payment-attempt/report.md?query=canceled) (object, optional)
  Information about the payment attempt cancelation.

- `description` (string, optional)
  An arbitrary string attached to the object. Often useful for displaying to users.

- [`failed`](https://docs.stripe.com/api/payment-record/report-payment-attempt/report.md?query=failed) (object, optional)
  Information about the payment attempt failure.

- [`guaranteed`](https://docs.stripe.com/api/payment-record/report-payment-attempt/report.md?query=guaranteed) (object, optional)
  Information about the payment attempt guarantee.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- `outcome` (enum, optional)
  The outcome of the reported payment.
Possible enum values:
  - `canceled`
    The payment was canceled.

  - `failed`
    The payment failed.

  - `guaranteed`
    The payment was guaranteed.

- [`payment_method_details`](https://docs.stripe.com/api/payment-record/report-payment-attempt/report.md?query=payment_method_details) (object, optional)
  Information about the Payment Method debited for this payment.

- [`shipping_details`](https://docs.stripe.com/api/payment-record/report-payment-attempt/report.md?query=shipping_details) (object, optional)
  Shipping information for this payment.

## Returns

The updated Payment Record object with a new latest_payment_attempt_record, or an error (for example, if the Payment Record already has funds guaranteed).
