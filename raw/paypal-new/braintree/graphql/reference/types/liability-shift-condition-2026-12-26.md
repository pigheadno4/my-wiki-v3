<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/liability-shift-condition.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# LiabilityShiftCondition

Enum · GraphQL API

If enrolled in Effortless Chargeback Protection, and in the event the transaction is disputed, these are the specific conditions under which the responsible party assumes liability for that chargeback.

## Values

- `ITEM_NOT_RECEIVED`
- `UNAUTHORIZED`

## Used by

- [LiabilityShift](/braintree/graphql/reference/types/liability-shift) — Object; conditions

## GraphQL definition

```graphql
enum LiabilityShiftCondition {
  ITEM_NOT_RECEIVED
  UNAUTHORIZED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
