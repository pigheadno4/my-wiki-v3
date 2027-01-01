<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-pre-dispute-program-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchPreDisputeProgramInput

Input · GraphQL API

Input fields for searching for a dispute with a given pre-dispute program.

## Fields

- `is` (`PreDisputeProgram`): The dispute's pre-dispute program is exactly this value.
- `in` (`[PreDisputeProgram!]`): The dispute's pre-dispute program is one of these values.

## Used by

- [DisputeSearchInput](/braintree/graphql/reference/types/dispute-search-input) — Input; preDisputeProgram

## GraphQL definition

```graphql
input SearchPreDisputeProgramInput {
  is: PreDisputeProgram
  in: [PreDisputeProgram!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
