<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/search-verification-status-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# SearchVerificationStatusInput

Input · GraphQL API

Input fields for searching for a verification with a given status.

## Fields

- `is` (`VerificationStatus`): The verification status is exactly this value.
- `in` (`[VerificationStatus!]`): The verification status is one of these values.

## Used by

- [VerificationSearchInput](/braintree/graphql/reference/types/verification-search-input) — Input; status

## GraphQL definition

```graphql
input SearchVerificationStatusInput {
  is: VerificationStatus
  in: [VerificationStatus!]
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
