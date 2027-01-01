<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/update-in-store-location-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# UpdateInStoreLocationInput

Input · GraphQL API

Input fields for updating an in-store location.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `locationId` (`ID!`) — required: ID of the location to be updated.
- `location` (`InStoreLocationUpdateInput!`) — required: Input fields to update an in-store location.

## Used by

- [updateInStoreLocation](/braintree/graphql/reference/mutations/update-in-store-location) — Mutation; input

## GraphQL definition

```graphql
input UpdateInStoreLocationInput {
  clientMutationId: String
  locationId: ID!
  location: InStoreLocationUpdateInput!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
