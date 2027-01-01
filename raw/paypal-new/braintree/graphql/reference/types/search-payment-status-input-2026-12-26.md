<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-payment-status-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchPaymentStatusInput

Input · GraphQL API

Input fields for searching for a transaction or refund with a given status.

## Fields

- `in` (`[PaymentStatus!]`): The transaction status is one of these values.

## Used by

- [PaymentSearchInput](/braintree/graphql/reference/types/payment-search-input) — Input; status

## GraphQL definition

```graphql
input SearchPaymentStatusInput {
  in: [PaymentStatus!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
