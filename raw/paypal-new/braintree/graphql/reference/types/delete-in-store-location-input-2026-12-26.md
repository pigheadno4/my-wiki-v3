<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-in-store-location-input.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteInStoreLocationInput

Input · GraphQL API

Top-level input fields for deleting an in-store location.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `locationId` (`ID!`) — required: ID of the location to be deleted.

## Used by

- [deleteInStoreLocation](/braintree/graphql/reference/mutations/delete-in-store-location) — Mutation; input

## GraphQL definition

```graphql
input DeleteInStoreLocationInput {
  clientMutationId: String
  locationId: ID!
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
