<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/recurring-type.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# RecurringType

Enum · GraphQL API

The type of recurring payment a transaction represents.

## Values

- `FIRST`
- `SUBSEQUENT`
- `UNSCHEDULED`

## Used by

- [TransactionInput](/braintree/graphql/reference/types/transaction-input) — Input; recurring

## GraphQL definition

```graphql
enum RecurringType {
  FIRST
  SUBSEQUENT
  UNSCHEDULED
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
