<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-in-store-location-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateInStoreLocationInput

Input · GraphQL API

Input fields for creating an in store location.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `location` (`InStoreLocationInput!`) — required: Input fields to create an in-store Location.

## Used by

- [createInStoreLocation](/braintree/graphql/reference/mutations/create-in-store-location) — Mutation; input

## GraphQL definition

```graphql
input CreateInStoreLocationInput {
  clientMutationId: String
  location: InStoreLocationInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
