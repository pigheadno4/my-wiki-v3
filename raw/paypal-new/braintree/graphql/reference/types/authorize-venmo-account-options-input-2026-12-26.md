<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/authorize-venmo-account-options-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# AuthorizeVenmoAccountOptionsInput

Input · GraphQL API

Input fields for authorizing a Venmo account.

## Fields

- `profileId` (`String`): Specifies which Venmo business profile to use for the transaction.

## Used by

- [AuthorizeVenmoAccountInput](/braintree/graphql/reference/types/authorize-venmo-account-input) — Input; options

## GraphQL definition

```graphql
input AuthorizeVenmoAccountOptionsInput {
  profileId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
