<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-ach-type-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchACHTypeInput

Input · GraphQL API

Input fields for searching for a transaction with a given ACH type.

## Fields

- `is` (`ACHType`): The ACH type used is exactly this value.
- `in` (`[ACHType!]`): The ACH type used is one of these values.

## Used by

- [TransactionSearchInput](/braintree/graphql/reference/types/transaction-search-input) — Input; achType

## GraphQL definition

```graphql
input SearchACHTypeInput {
  is: ACHType
  in: [ACHType!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
