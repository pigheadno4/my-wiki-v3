<!-- Source URL: https://docs.stripe.com/api/payment-record/report-payment-attempt-informational/report -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Report payment attempt informational

Report informational updates on the specified Payment Record.

## Request

```curl
curl https://api.stripe.com/v1/payment_records/pr_5RV730PrHyAEi/report_payment_attempt_informational \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "description=Updated payment description with additional context" \
  -d "metadata[order_id]=order_12345" \
  -d "metadata[updated_by]=customer_service" \
  -d "metadata[update_reason]=customer_inquiry" \
  -d "customer_details[name]=Jenny Rosen" \
  --data-urlencode "customer_details[email]=jenny.rosen@example.com" \
  --data-urlencode "customer_details[phone]=+15551234567" \
  -d "shipping_details[name]=Jenny Rosen" \
  -d "shipping_details[address][line1]=123 Main Street" \
  -d "shipping_details[address][line2]=Apt 4B" \
  -d "shipping_details[address][city]=San Francisco" \
  -d "shipping_details[address][state]=CA" \
  -d "shipping_details[address][postal_code]=94111" \
  -d "shipping_details[address][country]=US"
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
  "customer_details": {
    "name": "Jenny Rosen",
    "email": "jenny.rosen@example.com",
    "phone": "+15551234567"
  },
  "customer_presence": "on_session",
  "description": "Updated payment description with additional context",
  "latest_payment_attempt_record": "par_1ArV730PrHyQuG",
  "livemode": true,
  "metadata": {
    "order_id": "order_12345",
    "updated_by": "customer_service",
    "update_reason": "customer_inquiry"
  },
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
  "shipping_details": {
    "name": "Jenny Rosen",
    "address": {
      "line1": "123 Main Street",
      "line2": "Apt 4B",
      "city": "San Francisco",
      "state": "CA",
      "postal_code": "94111",
      "country": "US"
    }
  }
}
```

## Parameters

- `id` (string, required)
  The ID of the Payment Record.

- [`customer_details`](https://docs.stripe.com/api/payment-record/report-payment-attempt-informational/report.md?query=customer_details) (object, optional)
  Customer information for this payment.

- `description` (string, optional)
  An arbitrary string attached to the object. Often useful for displaying to users.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- [`shipping_details`](https://docs.stripe.com/api/payment-record/report-payment-attempt-informational/report.md?query=shipping_details) (object, optional)
  Shipping information for this payment.

## Returns

The updated Payment Record object.
