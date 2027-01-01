<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-dispute-status-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchDisputeStatusInput

Input · GraphQL API

Input fields for searching for a dispute with a given status.

## Fields

- `is` (`DisputeStatus`): The dispute status is exactly this value.
- `in` (`[DisputeStatus!]`): The dispute status is one of these values.

## Used by

- [DisputeSearchInput](/braintree/graphql/reference/types/dispute-search-input) — Input; status

## GraphQL definition

```graphql
input SearchDisputeStatusInput {
  is: DisputeStatus
  in: [DisputeStatus!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
