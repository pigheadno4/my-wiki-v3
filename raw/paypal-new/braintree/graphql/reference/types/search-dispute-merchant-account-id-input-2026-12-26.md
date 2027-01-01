<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-dispute-merchant-account-id-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchDisputeMerchantAccountIdInput

Input · GraphQL API

Input fields for searching disputes with merchant account id criteria.

## Fields

- `is` (`String`): Field is exactly this value.
- `in` (`[String!]`): Field is one of these values.
- `isNot` (`String`): Field is not this value.
- `startsWith` (`String`): Field starts with this value.
- `endsWith` (`String`): Field ends with this value.
- `contains` (`String`): Field contains this value.

## Used by

- [DisputeTransactionSearchInput](/braintree/graphql/reference/types/dispute-transaction-search-input) — Input; merchantAccountId

## GraphQL definition

```graphql
input SearchDisputeMerchantAccountIdInput {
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
