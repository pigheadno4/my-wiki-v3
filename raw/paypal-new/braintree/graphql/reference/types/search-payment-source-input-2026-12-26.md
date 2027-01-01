<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-payment-source-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchPaymentSourceInput

Input · GraphQL API

Input fields for searching for a transaction or refund created with a given source.

## Fields

- `in` (`[PaymentSource!]`): The transaction source is one of these values.

## Used by

- [PaymentSearchInput](/braintree/graphql/reference/types/payment-search-input) — Input; source
- [RefundSearchInput](/braintree/graphql/reference/types/refund-search-input) — Input; source

## GraphQL definition

```graphql
input SearchPaymentSourceInput {
  in: [PaymentSource!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
