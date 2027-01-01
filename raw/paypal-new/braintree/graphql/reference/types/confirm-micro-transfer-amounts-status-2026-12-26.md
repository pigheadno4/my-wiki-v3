<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/confirm-micro-transfer-amounts-status.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ConfirmMicroTransferAmountsStatus

Enum · GraphQL API

The status of a micro-transfer amount confirmation.

## Values

- `AMOUNTS_DO_NOT_MATCH`
- `CONFIRMED`
- `TOO_MANY_ATTEMPTS`

## Used by

- [ConfirmMicroTransferAmountsPayload](/braintree/graphql/reference/types/confirm-micro-transfer-amounts-payload) — Object; status

## GraphQL definition

```graphql
enum ConfirmMicroTransferAmountsStatus {
  AMOUNTS_DO_NOT_MATCH
  CONFIRMED
  TOO_MANY_ATTEMPTS
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
