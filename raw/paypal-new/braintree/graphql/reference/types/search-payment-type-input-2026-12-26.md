<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-payment-type-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchPaymentTypeInput

Input · GraphQL API

Input fields for searching for payments by implementing type.

## Fields

- `in` (`[PaymentSearchType!]`): The payment is a transaction and/or a refund.

## Used by

- [PaymentSearchInput](/braintree/graphql/reference/types/payment-search-input) — Input; type

## GraphQL definition

```graphql
input SearchPaymentTypeInput {
  in: [PaymentSearchType!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
