<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-dispute-type-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchDisputeTypeInput

Input · GraphQL API

Input fields for searching for a dispute with a given type.

## Fields

- `is` (`DisputeType`): The dispute type is exactly this value.
- `in` (`[DisputeType!]`): The dispute type is one of these values.

## Used by

- [DisputeSearchInput](/braintree/graphql/reference/types/dispute-search-input) — Input; type

## GraphQL definition

```graphql
input SearchDisputeTypeInput {
  is: DisputeType
  in: [DisputeType!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
