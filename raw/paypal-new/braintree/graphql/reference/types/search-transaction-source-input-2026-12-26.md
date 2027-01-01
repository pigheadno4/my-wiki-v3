<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-transaction-source-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchTransactionSourceInput

Input · GraphQL API

Input fields for searching for a transaction created with a given source.

## Fields

- `in` (`[PaymentSource!]`): The transaction source is one of these values.

## Used by

- [DisputeTransactionSearchInput](/braintree/graphql/reference/types/dispute-transaction-search-input) — Input; transactionSource
- [TransactionSearchInput](/braintree/graphql/reference/types/transaction-search-input) — Input; source

## GraphQL definition

```graphql
input SearchTransactionSourceInput {
  in: [PaymentSource!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
