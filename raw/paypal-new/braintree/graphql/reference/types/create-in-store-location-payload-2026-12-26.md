<!-- Source URL: https://developer.paypal.com/braintree/graphql/reference/types/create-in-store-location-payload.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

# CreateInStoreLocationPayload

Object · GraphQL API

Top-level fields returned when creating an in-store location.

## Fields

- `clientMutationId` (`String`): An identifier used to reconcile requests and responses. 255 characters maximum.
- `location` (`InStoreLocation`): The in-store location.

## Used by

- [createInStoreLocation](/braintree/graphql/reference/mutations/create-in-store-location) — Mutation

## GraphQL definition

```graphql
type CreateInStoreLocationPayload {
  clientMutationId: String
  location: InStoreLocation
}
```

---

[View the complete GraphQL schema on GitHub](https://raw.githubusercontent.com/braintree/graphql-api/refs/heads/master/schema.graphql)
