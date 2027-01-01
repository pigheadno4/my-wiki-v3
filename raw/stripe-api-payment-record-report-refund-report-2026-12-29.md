<!-- Source URL: https://docs.stripe.com/api/payment-record/report-refund/report -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Report a refund

Report that the most recent payment attempt on the specified Payment Record was refunded.

## Request

```curl
curl https://api.stripe.com/v1/payment_records/pr_5RV730PrHyAEi/report_refund \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "processor_details[type]=custom" \
  -d "processor_details[custom][refund_reference]=refund_12345" \
  -d outcome=refunded \
  -d "refunded[refunded_at]=1730253480" \
  -d "amount[currency]=usd" \
  -d "amount[value]=1000" \
  -d initiated_at=1730253470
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
    "value": 1000
  },
  "amount_refunded": {
    "currency": "usd",
    "value": 1000
  },
  "amount_requested": {
    "currency": "usd",
    "value": 1000
  },
  "created": 1730211363,
  "customer_details": null,
  "customer_presence": "on_session",
  "description": "computer software",
  "latest_payment_attempt_record": "par_1ArV730PrHyQuG",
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

- [`processor_details`](https://docs.stripe.com/api/payment-record/report-refund/report.md?query=processor_details) (object, required)
  Processor information for this refund.

- [`amount`](https://docs.stripe.com/api/payment-record/report-refund/report.md?query=amount) (object, optional)
  The amount to refund, as an object with `currency` and a positive integer `value` in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal). Can refund only up to the remaining, unrefunded amount of the payment.

- `initiated_at` (timestamp, optional)
  When the reported refund was initiated. Measured in seconds since the Unix epoch.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- `outcome` (enum, optional)
  The outcome of the reported refund.
Possible enum values:
  - `refunded`
    The payment was refunded.

- [`refunded`](https://docs.stripe.com/api/payment-record/report-refund/report.md?query=refunded) (object, optional)
  Information about the payment attempt refund.

## Returns

The updated Payment Record object with its most recent payment attempt refunded.
