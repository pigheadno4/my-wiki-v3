<!-- Source URL: https://docs.stripe.com/api/refunds/cancel -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Cancel a refund

Cancels a refund with a status of `requires_action`.

You can’t cancel refunds in other states. Only refunds for payment methods that require customer action can enter the `requires_action` state.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createCharge
POST /v1/charges {"amount":1099,"currency":"usd","source":"tok_visa"}
2. createRefund
POST /v1/refunds {"charge":"${node.prerequisites.createCharge.createCharge:id}"}

## Request

```curl
curl -X POST https://api.stripe.com/v1/refunds/{{REFUND_ID}}/cancel \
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
  "failure_balance_transaction": "txn_3MmlLrLkdIwHu7ix0uke3Ezy",
  "failure_reason": "merchant_request",
  "metadata": {},
  "payment_intent": "pi_1GszsK2eZvKYlo2CfhZyoZLp",
  "reason": null,
  "receipt_number": null,
  "source_transfer_reversal": null,
  "status": "canceled",
  "transfer_reversal": null
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

## Returns

Returns the refund object if the cancellation succeeds. This call raises [an error](https://docs.stripe.com/api/refunds/cancel.md#errors) if you can’t cancel the refund.
