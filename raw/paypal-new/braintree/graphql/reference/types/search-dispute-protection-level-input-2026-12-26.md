<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-dispute-protection-level-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchDisputeProtectionLevelInput

Input · GraphQL API

Input fields for searching for a dispute with a given protection level.

## Fields

- `is` (`DisputeProtectionLevel`): The dispute's protection level is exactly this value.
- `in` (`[DisputeProtectionLevel!]`): The dispute's protection level is one of these values.

## Used by

- [DisputeSearchInput](/braintree/graphql/reference/types/dispute-search-input) — Input; protectionLevel

## GraphQL definition

```graphql
input SearchDisputeProtectionLevelInput {
  is: DisputeProtectionLevel
  in: [DisputeProtectionLevel!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
