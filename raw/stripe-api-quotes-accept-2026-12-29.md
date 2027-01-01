<!-- Source URL: https://docs.stripe.com/api/quotes/accept -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Accept a quote

Accepts the specified quote.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createCustomer
POST /v1/customers {"name":"Jenny Rosen","email":"jennyrosen@example.com"}
2. createPrice
POST /v1/prices {"currency":"usd","unit_amount":1000,"recurring":{"interval":"month"},"product_data":{"name":"Gold Plan"}}
3. createQuote
POST /v1/quotes {"customer":"${node.prerequisites.createCustomer.createCustomer:id}","line_items":[{"price":"${node.prerequisites.createPrice.createPrice:id}","quantity":2}]}

## Request

```curl
curl -X POST https://api.stripe.com/v1/quotes/{{QUOTE_ID}}/accept \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "qt_1Mr7YsLkdIwHu7ixoRgFs97D",
  "object": "quote",
  "amount_subtotal": 2198,
  "amount_total": 2198,
  "application": null,
  "application_fee_amount": null,
  "application_fee_percent": null,
  "automatic_tax": {
    "enabled": false,
    "liability": null,
    "status": null
  },
  "collection_method": "charge_automatically",
  "computed": {
    "recurring": null,
    "upfront": {
      "amount_subtotal": 2198,
      "amount_total": 2198,
      "total_details": {
        "amount_discount": 0,
        "amount_shipping": 0,
        "amount_tax": 0
      }
    }
  },
  "created": 1680129226,
  "currency": "usd",
  "customer": "cus_NcMHflMGStIAoB",
  "default_tax_rates": [],
  "description": null,
  "discounts": [],
  "expires_at": 1682721226,
  "footer": null,
  "from_quote": null,
  "header": null,
  "invoice": "in_1Mr7YtLkdIwHu7ixzgJJpJ3L",
  "invoice_settings": {
    "days_until_due": null,
    "issuer": {
      "type": "self"
    }
  },
  "livemode": false,
  "metadata": {},
  "number": "QT-7F68F7D2-0001-1",
  "on_behalf_of": null,
  "status": "accepted",
  "status_transitions": {
    "accepted_at": 1680129227,
    "canceled_at": null,
    "finalized_at": 1680129227
  },
  "subscription": null,
  "subscription_data": {
    "description": null,
    "effective_date": null,
    "trial_period_days": null
  },
  "subscription_schedule": null,
  "test_clock": null,
  "total_details": {
    "amount_discount": 0,
    "amount_shipping": 0,
    "amount_tax": 0
  },
  "transfer_data": null
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns an accepted quote and creates an invoice, subscription or subscription schedule. Raises [an error](https://docs.stripe.com/api/quotes/accept.md#errors) otherwise.
