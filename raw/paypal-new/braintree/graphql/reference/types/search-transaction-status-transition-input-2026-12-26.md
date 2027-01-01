<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-transaction-status-transition-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchTransactionStatusTransitionInput

Input · GraphQL API

Transaction status transition times. Used only by transaction searches. A subset of `SearchPaymentStatusTransitionInput` with only the four fields supported by transaction search.

## Fields

- `failedAt` (`SearchTimestampInput`): Find transactions with a given failed at time.
- `settledAt` (`SearchTimestampInput`): Find transactions with a given settled at time.
- `submittedForSettlementAt` (`SearchTimestampInput`): Find transactions with a given submitted for settlement time.
- `voidedAt` (`SearchTimestampInput`): Find transactions with a given voided at time.

## Used by

- [TransactionSearchInput](/braintree/graphql/reference/types/transaction-search-input) — Input; statusTransition

## GraphQL definition

```graphql
input SearchTransactionStatusTransitionInput {
  failedAt: SearchTimestampInput
  settledAt: SearchTimestampInput
  submittedForSettlementAt: SearchTimestampInput
  voidedAt: SearchTimestampInput
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
