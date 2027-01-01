<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/charge-venmo-account-options-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# ChargeVenmoAccountOptionsInput

Input · GraphQL API

Input fields for creating a Pay with Venmo transaction.

## Fields

- `profileId` (`String`): Specifies which Venmo business profile to use for the transaction.

## Used by

- [ChargeVenmoAccountInput](/braintree/graphql/reference/types/charge-venmo-account-input) — Input; options

## GraphQL definition

```graphql
input ChargeVenmoAccountOptionsInput {
  profileId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
