<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/transaction-shipping-method.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# TransactionShippingMethod

Enum · GraphQL API

Shipping method.

## Values

- `ELECTRONIC`
- `GROUND`
- `NEXT_DAY`
- `PICKUP_IN_STORE`
- `PRIORITY`
- `SAME_DAY`
- `SHIP_TO_STORE`

## Used by

- [TransactionShipping](/braintree/graphql/reference/types/transaction-shipping) — Object; shippingMethod
- [TransactionShippingInput](/braintree/graphql/reference/types/transaction-shipping-input) — Input; shippingMethod

## GraphQL definition

```graphql
enum TransactionShippingMethod {
  ELECTRONIC
  GROUND
  NEXT_DAY
  PICKUP_IN_STORE
  PRIORITY
  SAME_DAY
  SHIP_TO_STORE
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
