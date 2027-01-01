<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-payment-merchant-account-id-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchPaymentMerchantAccountIdInput

Input · GraphQL API

Input fields for searching transactions with merchant account id criteria.

## Fields

- `is` (`String`): Field is exactly this value.
- `in` (`[String!]`): Field is one of these values.
- `isNot` (`String`): Field is not this value.
- `startsWith` (`String`): Field starts with this value.
- `endsWith` (`String`): Field ends with this value.
- `contains` (`String`): Field contains this value.

## Used by

- [PaymentSearchInput](/braintree/graphql/reference/types/payment-search-input) — Input; merchantAccountId
- [RefundSearchInput](/braintree/graphql/reference/types/refund-search-input) — Input; merchantAccountId
- [TransactionSearchInput](/braintree/graphql/reference/types/transaction-search-input) — Input; merchantAccountId

## GraphQL definition

```graphql
input SearchPaymentMerchantAccountIdInput {
  is: String
  in: [String!]
  isNot: String
  startsWith: String
  endsWith: String
  contains: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
