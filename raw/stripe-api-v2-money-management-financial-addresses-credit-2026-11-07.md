<!-- Source URL: https://docs.stripe.com/api/v2/money-management/financial-addresses/credit -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Credit a Financial Address

Simulate crediting a FinancialAddress in a Sandbox environment. This can be used to add virtual funds and increase your balance for testing.

## Request

```curl
curl -X POST https://api.stripe.com/v2/money_management/test_helpers/financial_addresses/finaddr_test_61O6nHqDsFuMtECYR16O0lef0dSQgZ0EhGyZsQCXQMls/credit \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-10-28.endive" \
  --json '{
    "amount": {
        "value": 2500,
        "currency": "usd"
    },
    "network": "ach"
  }'
```

### Response

```json
{
  "object": "v2.money_management.financial_address_credit_simulation",
  "status": "accepted",
  "livemode": true
}
```

## Parameters

- [`amount`](https://docs.stripe.com/api/v2/money-management/financial-addresses/credit.md?query=amount) (object, required)
  Object containing the amount value and currency to credit.

- `network` (enum, required)
  The network to use in simulating the funds flow. This will be the reflected in the resulting ReceivedCredit.
Possible enum values:
  - `ach`
    US - The Automated Clearing House (ACH) money movement.

  - `chaps`
    UK - Clearing House Automated Payment System (CHAPS) money movement.

  - `fedwire`
    US - Fedwire money movement.

  - `fps`
    UK - Faster Payments System (FPS) money movement.

  - `rtp`
    US - Real-Time Payments (RTP) money movement.

  - `sepa`
    SEPA money movement.

- `statement_descriptor` (string, optional)
  String explaining funds flow. Use this field to populate the statement descriptor of the ReceivedCredit created as an eventual result of this simulation.

## Returns

Returns a [Financial Address Credit Simulation object](https://docs.stripe.com/api/v2/money-management/financial-addresses/credit-simulation/object.md).

## Error Codes

| HTTP status code | Code | Description |
| --- | --- | --- |
| 400 | financial_account_balance_does_not_support_currency |  |
| 400 | financial_account_capability_not_enabled | Error thrown when attempting to add currencies that require capabilities that are not enabled. |
| 400 | financial_account_capability_restricted | Error thrown when attempting to add currencies that require capabilities that are restricted. |
| 400 | financial_address_not_active |  |
| 400 | financial_addresses_api_only_in_sandbox |  |
| 400 | storer_capability_missing | The required storer capabilities are missing. |
| 400 | storer_capability_not_active | The required storer capabilities are not active. |
| 400 | unsupported_currency | The currency is not supported for Financial Accounts. |
| 404 | not_found | The resource wasn’t found. |
| 409 | idempotency_error | An idempotent retry occurred with different request parameters. |
