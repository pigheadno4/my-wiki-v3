<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/delete-in-store-location-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# DeleteInStoreLocationPayload

Object · GraphQL API

Top-level fields returned when deleting an in-store location.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.

## Used by

- [deleteInStoreLocation](/braintree/graphql/reference/mutations/delete-in-store-location) — Mutation

## GraphQL definition

```graphql
type DeleteInStoreLocationPayload {
  clientMutationId: String
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
