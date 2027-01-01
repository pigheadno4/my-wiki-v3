<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-processing-mode-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchProcessingModeInput

Input · GraphQL API

Input fields for searching for transactions with a given processing mode.

## Fields

- `is` (`ProcessingMode`): This value represents the processing mode used to create a transaction.
- `in` (`[ProcessingMode!]`): These values represent the processing mode used to create a transaction.

## Used by

- [PaymentSearchInput](/braintree/graphql/reference/types/payment-search-input) — Input; processingMode
- [RefundSearchInput](/braintree/graphql/reference/types/refund-search-input) — Input; processingMode
- [TransactionSearchInput](/braintree/graphql/reference/types/transaction-search-input) — Input; processingMode

## GraphQL definition

```graphql
input SearchProcessingModeInput {
  is: ProcessingMode
  in: [ProcessingMode!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
