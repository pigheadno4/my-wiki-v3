<!-- Source URL: https://docs.stripe.com/api/refunds/retrieve -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retrieve a refund

Retrieves the details of an existing refund.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createCharge
POST /v1/charges {"amount":1099,"currency":"usd","source":"tok_visa"}
2. createRefund
POST /v1/refunds {"charge":"${node.prerequisites.createCharge.createCharge:id}"}

## Request

```curl
curl https://api.stripe.com/v1/refunds/{{REFUND_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive"
```

### Response

```json
{
  "id": "re_1Nispe2eZvKYlo2Cd31jOCgZ",
  "object": "refund",
  "amount": 1000,
  "balance_transaction": "txn_1Nispe2eZvKYlo2CYezqFhEx",
  "charge": "ch_1NirD82eZvKYlo2CIvbtLWuY",
  "created": 1692942318,
  "currency": "usd",
  "destination_details": {
    "card": {
      "reference": "123456789012",
      "reference_status": "available",
      "reference_type": "acquirer_reference_number",
      "type": "refund"
    },
    "type": "card"
  },
  "metadata": {},
  "payment_intent": "pi_1GszsK2eZvKYlo2CfhZyoZLp",
  "reason": null,
  "receipt_number": null,
  "source_transfer_reversal": null,
  "status": "succeeded",
  "transfer_reversal": null
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns a refund if you provide a valid ID. Raises [an error](https://docs.stripe.com/api/refunds/retrieve.md#errors) otherwise.
