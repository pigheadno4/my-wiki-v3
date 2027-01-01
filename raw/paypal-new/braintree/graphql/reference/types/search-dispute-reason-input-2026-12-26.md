<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-dispute-reason-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchDisputeReasonInput

Input · GraphQL API

Input fields for searching for a dispute with a given reason description.

## Fields

- `in` (`[DisputeReason!]`): The dispute reason is one of these values.

## Used by

- [DisputeSearchInput](/braintree/graphql/reference/types/dispute-search-input) — Input; reason

## GraphQL definition

```graphql
input SearchDisputeReasonInput {
  in: [DisputeReason!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
