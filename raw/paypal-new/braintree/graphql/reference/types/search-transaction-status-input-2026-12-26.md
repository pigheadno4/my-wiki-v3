<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-transaction-status-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchTransactionStatusInput

Input · GraphQL API

Input fields for searching for a transaction with a given status.

## Fields

- `is` (`PaymentStatus`): The transaction status is exactly this value.
- `in` (`[PaymentStatus!]`): The transaction status is one of these values.

## Used by

- [RefundSearchInput](/braintree/graphql/reference/types/refund-search-input) — Input; status
- [TransactionSearchInput](/braintree/graphql/reference/types/transaction-search-input) — Input; status

## GraphQL definition

```graphql
input SearchTransactionStatusInput {
  is: PaymentStatus
  in: [PaymentStatus!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
